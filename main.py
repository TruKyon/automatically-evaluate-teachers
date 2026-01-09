import time
import getpass
import re
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select
from webdriver_manager.chrome import ChromeDriverManager

def handle_alert(driver):
    try:
        WebDriverWait(driver, 3).until(EC.alert_is_present())
        alert = driver.switch_to.alert
        print(f"!!! Alert: {alert.text}")
        alert.accept()
        return True
    except:
        return False

def check_login_success(driver):
    try:
        if len(driver.find_elements(By.XPATH, "//a[contains(text(), 'Đăng xuất')] | //a[contains(text(), 'Logout')]")) > 0:
            return True
        return False
    except:
        return False

def fill_rating_4_5(driver):
    try:
        radios = driver.find_elements(By.CSS_SELECTOR, "input[type='radio']")
        groups = {}
        for r in radios:
            name = r.get_attribute("name")
            if name not in groups: groups[name] = []
            groups[name].append(r)
        
        if not groups: return False
        
        idx = 0
        for name, opts in groups.items():
            if not opts: continue
            if len(opts) >= 5:
                # Chẵn -> 4, Lẻ -> 5
                target = opts[3] if idx % 2 == 0 else opts[4]
            else:
                target = opts[-1]
            try:
                driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", target)
                target.click()
            except:
                driver.execute_script("arguments[0].click();", target)
            idx += 1
        return True
    except: return False

def auto_evaluate(text_comment, username, password):
    user_part = username.split('@')[0]
    match = re.search(r'(\d+)', user_part)
    student_id = match.group(1) if match else user_part

    print(">>> CHẠY TOOL V16 (SKIP PROCESSED)...")
    options = webdriver.ChromeOptions()
    try:
        service = Service(ChromeDriverManager().install())
        driver = webdriver.Chrome(service=service, options=options)
    except Exception as e:
        print("Driver Error:", e); return

    try:
        # STEP 1: LOGIN
        print(">>> 1. Login Flow...")
        driver.get("https://sis.utc.edu.vn/")
        time.sleep(2)

        if not check_login_success(driver):
            try:
                btn = driver.find_element(By.XPATH, "//a[contains(text(), 'Đăng nhập')] | //input[@value='Đăng nhập'] | //button[contains(text(), 'Đăng nhập')]")
                btn.click()
                time.sleep(2)
            except: pass

            try:
                wait = WebDriverWait(driver, 10)
                if len(driver.find_elements(By.NAME, "loginfmt")) > 0 or "microsoftonline" in driver.current_url:
                    email_field = wait.until(EC.visibility_of_element_located((By.NAME, "loginfmt")))
                    email_field.clear(); email_field.send_keys(username)
                    driver.find_element(By.ID, "idSIButton9").click()
                    pass_field = wait.until(EC.visibility_of_element_located((By.NAME, "passwd")))
                    pass_field.send_keys(password)
                    time.sleep(1)
                    driver.find_element(By.ID, "idSIButton9").click()
                    try: wait.until(EC.element_to_be_clickable((By.ID, "idSIButton9"))).click()
                    except: pass
            except: pass

        print(">>> Đợi chuyển về trang chủ...")
        try:
            WebDriverWait(driver, 60).until(lambda d: "sis.utc.edu.vn" in d.current_url and (len(d.find_elements(By.XPATH, "//a[contains(text(), 'Đăng xuất')]")) > 0))
        except: pass

        # STEP 2: OVERVIEW
        print(">>> 2. Vào Overview...")
        driver.get("https://sis.utc.edu.vn/survey/overview.php")
        time.sleep(3)
        handle_alert(driver)

        # STEP 3: BANNER
        print(">>> 3. Tìm Banner...")
        try:
            path = "//*[contains(text(), 'Lấy ý kiến') or contains(text(), 'Bạn chưa hoàn thành')]"
            banners = driver.find_elements(By.XPATH, path)
            for b in banners:
                if b.is_displayed():
                    driver.execute_script("arguments[0].click();", b)
                    time.sleep(3)
                    break
        except: pass

        # STEP 4: LOOP DROPDOWN (LOGIC MỚI: SKIP PROCESSED)
        print(">>> 4. Bắt đầu xử lý...")
        
        # Danh sách các môn đã xử lý trong phiên chạy này
        processed_subjects = set()
        
        while True:
            time.sleep(2)
            handle_alert(driver)
            
            # Check Dropdown
            try:
                select_elem = driver.find_element(By.TAG_NAME, "select")
                if not select_elem.is_displayed(): raise Exception
            except:
                print(">>> Không thấy Dropdown. (Check ID input...)")
                try: 
                     inp = driver.find_element(By.XPATH, "//input[@type='text']")
                     if inp.is_displayed():
                        print(f">>> Nhập lại ID {student_id}...")
                        inp.clear(); inp.send_keys(student_id); inp.send_keys(u'\ue007')
                        time.sleep(3)
                        continue
                except: pass
                # Nếu vẫn không thấy dropdown thì dừng
                print(">>> Vẫn không thấy Dropdown. Kết thúc.")
                break

            # Quét options
            sel = Select(select_elem)
            target = None
            
            # Lọc ra danh sách các môn chưa đánh giá
            # VÀ chưa nằm trong danh sách đã làm (processed_subjects)
            candidate_options = []
            for opt in sel.options:
                txt = opt.text
                if "Chưa đánh giá" in txt:
                    candidate_options.append(txt)
            
            # Chọn môn đầu tiên chưa làm
            for txt in candidate_options:
                if txt not in processed_subjects:
                    target = txt
                    break
            
            if not target:
                print(">>> Đã xử lý xong hết các môn 'Chưa đánh giá' trong danh sách hiện tại.")
                print(f"    (Tổng số môn đã làm: {len(processed_subjects)})")
                break
            
            print(f"\n>>> Đang làm môn: {target}")
            # Đánh dấu đã làm
            processed_subjects.add(target)
            
            # Chọn môn
            sel = Select(driver.find_element(By.TAG_NAME, "select"))
            sel.select_by_visible_text(target)
            time.sleep(3)
            
            # Check ID lại sau khi reload
            handle_alert(driver)
            try:
                inp = driver.find_elements(By.XPATH, "//input[contains(@id,'code') or contains(@name,'sv')]")
                if inp and inp[0].is_displayed():
                    inp[0].send_keys(student_id); inp[0].send_keys(u'\ue007')
                    time.sleep(2)
            except: pass

            # Điền form
            if fill_rating_4_5(driver):
                try: 
                    for ta in driver.find_elements(By.TAG_NAME, "textarea"):
                         if ta.is_displayed(): ta.send_keys(text_comment)
                except: pass
                
                print("    -> Submit (Tự động chuyển môn khác)...")
                try:
                    btns = driver.find_elements(By.XPATH, "//input[@type='submit'] | //button[contains(text(), 'Gửi')] | //button[contains(text(), 'Lưu')] | //input[@value='Gửi']")
                    if btns:
                        driver.execute_script("arguments[0].click();", btns[-1])
                        time.sleep(4)
                        handle_alert(driver)
                    else:
                        print("!!! Không thấy nút Gửi.")
                except: pass
            else:
                print("!!! Form lỗi. Bỏ qua môn này.")

    except Exception as e:
        print(f"FATAL ERROR: {e}")

    try:
        while True:
            if input("Quit (q): ") == 'q': break
    except: pass
    driver.quit()

if __name__ == "__main__":
    print("--- SIS AUTO V16 (SMART LOOP) ---")
    user = input("Email: ")
    pwd = getpass.getpass("Pass: ")
    auto_evaluate("Giảng viên nhiệt tình, dễ hiểu.", user, pwd)
