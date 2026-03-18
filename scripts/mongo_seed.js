

// Seleccionar base de datos (sintaxis válida para mongo y mongosh)
db = db.getSiblingDB("acortador_db");

// Eliminar colección si existe (reset limpio)
db.link_images.drop();

// ── Crear colección e insertar documentos
db.link_images.insertMany([
    {
        link_id   : 1,
        short_code: "abc123",
        image_url : "https://www.google.com/images/branding/googlelogo/1x/googlelogo_color_272x92dp.png",
        clicks    : 0,
        created_at: new Date()
    },
    {
        link_id   : 2,
        short_code: "xyz789",
        image_url : "https://github.githubassets.com/images/modules/logos_page/GitHub-Mark.png",
        clicks    : 0,
        created_at: new Date()
    },
    {
        link_id   : 3,
        short_code: "py0001",
        image_url : "https://www.python.org/static/community_logos/python-logo-master-v3-TM.png",
        clicks    : 0,
        created_at: new Date()
    },
    {
        link_id   : 4,
        short_code: "flsk01",
        image_url : "https://flask.palletsprojects.com/en/3.0.x/_images/flask-horizontal.png",
        clicks    : 0,
        created_at: new Date()
    }
]);

// ── Índices
db.link_images.createIndex({ short_code: 1 }, { unique: true });
db.link_images.createIndex({ link_id: 1 });

// ── Verificar
print("=== Documentos insertados en link_images ===");
db.link_images.find().forEach(doc => printjson(doc));
print("MongoDB seed completado exitosamente.");
