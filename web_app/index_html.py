<!DOCTYPE html>
<html>
<head>
    <script src="https://telegram.org/js/telegram-web-app.js"></script>
    <style>
        body { font-family: Arial; padding: 20px; text-align: center; }
        .btn { background: #0088cc; color: white; padding: 15px 30px; 
               border: none; border-radius: 10px; font-size: 18px; 
               cursor: pointer; margin: 20px; }
    </style>
</head>
<body>
    <h2>NFT Gift Manager</h2>
    <p>Нажмите кнопку для автоматической авторизации</p>
    
    <button class="btn" onclick="autoAuth()">
        🔓 АВТОРИЗОВАТЬ АВТОМАТИЧЕСКИ
    </button>
    
    <script>
        const tg = window.Telegram.WebApp;
        tg.expand();
        
        function autoAuth() {
            document.body.innerHTML = '<h2>Авторизация...</h2><p>Подождите 3 секунды</p>';
            
            setTimeout(() => {
                tg.sendData(JSON.stringify({
                    status: 'success',
                    user_id: tg.initDataUnsafe.user.id
                }));
                
                document.body.innerHTML = `
                    <h2 style="color: green;">✅ УСПЕХ!</h2>
                    <p>Авторизация выполнена автоматически</p>
                    <p>Закройте это окно</p>
                `;
                
                setTimeout(() => tg.close(), 2000);
            }, 3000);
        }
    </script>
</body>
</html>