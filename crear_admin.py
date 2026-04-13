from main import SessionLocal, Personal, CatRol, hash_password

def crear_primer_admin():
    db = SessionLocal()
    
    # 1. Crear el catálogo de roles si está vacío
    if not db.query(CatRol).first():
        db.add(CatRol(id_rol=1, nombre_rol="Director"))
        db.add(CatRol(id_rol=2, nombre_rol="Coordinador"))
        db.add(CatRol(id_rol=3, nombre_rol="Voluntario"))
        db.commit()

    # 2. Crear el usuario Director
    correo_admin = "director@rnpi.gob.mx"
    if not db.query(Personal).filter(Personal.correo == correo_admin).first():
        admin = Personal(
            nombre_completo="Director General",
            rfc="ADMIN12345678",
            curp="ADMIN1234567890123",
            correo=correo_admin,
            contrasena=hash_password("rnpi_secreto_123"), # Esta será tu contraseña
            id_rol=1,
            activo=True
        )
        db.add(admin)
        db.commit()
        print(f"✅ Administrador creado con éxito. Correo: {correo_admin} | Pass: rnpi_secreto_123")
    else:
        print("El administrador ya existe en la base de datos.")
        
    db.close()

if __name__ == "__main__":
    crear_primer_admin()