import os

try:
    import resend
except ImportError:
    resend = None


def send_email(to_email: str | None, subject: str, body: str) -> bool:
    if not to_email:
        print("[send_email] Error: No se proporcionó email destinatario")
        return False

    api_key = os.getenv("RESEND_API_KEY")
    from_email = os.getenv("FROM_EMAIL", "noreply@tu-dominio.com")
    
    print(f"[send_email] Intentando enviar email...")
    print(f"[send_email] Destinatario: {to_email}")
    print(f"[send_email] Asunto: {subject}")
    print(f"[send_email] API Key configurada: {'Sí' if api_key else 'No'}")
    print(f"[send_email] Resend instalado: {'Sí' if resend else 'No'}")
    
    # Si no hay API key o no está instalado resend, simular envío
    if not api_key or not resend:
        print(f"[send_email] Simulación -> {to_email}: {subject}")
        print(f"[send_email] Cuerpo: {body}")
        print(f"[send_email] Para envío real, configura RESEND_API_KEY en variables de entorno")
        return True

    try:
        resend.api_key = api_key
        
        # Enviar email
        params = {
            "from": from_email,
            "to": [to_email],
            "subject": subject,
            "html": f"<p>{body}</p>"
        }
        
        print(f"[send_email] Enviando desde: {from_email}")
        email = resend.Emails.send(params)
        print(f"[send_email] ✅ Enviado exitosamente -> {to_email}: {subject}")
        return True
        
    except Exception as e:
        print(f"[send_email] ❌ Error enviando email a {to_email}: {str(e)}")
        print(f"[send_email] Tipo de error: {type(e).__name__}")
        if hasattr(e, 'response'):
            print(f"[send_email] Respuesta de la API: {e.response}")
        print(f"[send_email] Verifica que tu API key sea válida y tu dominio esté verificado en Resend")
        return False