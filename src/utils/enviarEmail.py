from email.message import EmailMessage
import smtplib

def enviarEmail(nomeProduto, caminhoArquivo):
    print("Enviando email...")
    caminhoPDF = caminhoArquivo.replace(".xlsx", ".pdf")
    
    destinatario = "e_mail_destinatario@gmail.com"
    remetente = "seu_e_mail@gmail.com"
    senha_app = "senha_de_aplicativo"  # Use a senha de aplicativo gerada para sua conta de email
    
    msg = EmailMessage()
    msg["Subject"] = f"Relatório de Preços Do {nomeProduto.capitalize()}"
    msg["From"] = remetente
    msg["To"] = destinatario
    
    msg.set_content("Segue em anexo o relatório de preços atualizado.")
    with open(caminhoPDF, "rb") as arquivo:
        msg.add_attachment(
            arquivo.read(),
            maintype="application",
            subtype="pdf",
            filename=caminhoPDF.split("/")[-1]
        )
        
    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
        smtp.login(remetente, senha_app)
        smtp.send_message(msg)