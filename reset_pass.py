from main import SessionLocal, Personal, hash_password

def resetear_password():
    db = SessionLocal()
    # Buscamos al director
    admin = db.query(Personal).filter(Personal.correo == "director@rnpi.gob.mx").first()
    
    if admin:
        # Forzamos la nueva contraseña ENCRIPTADA
        admin.contrasena = hash_password("rnpi_secreto_123")
        db.commit()
        print("✅ Contraseña actualizada y encriptada correctamente.")
    else:
        print("❌ El usuario no existe. Asegúrate de haber ejecutado crear_admin.py")
        
    db.close()

if __name__ == "__main__":
    resetear_password()