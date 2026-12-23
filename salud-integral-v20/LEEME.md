# Sitio Salud Integral (saludintegral.site)

**El sitio publicado es la carpeta `dist/`. Se edita directamente ahí.** No hay que construir nada.

> No existe un generador vigente. El antiguo (`build.py`) está en `archivo-generador-antiguo/` solo como referencia: no lo use para publicar, porque le faltan muchas páginas actuales.

## Carpetas
- `dist/`: el sitio. Español en la raíz, inglés en `dist/en/`. `dist/privado/` contiene los productos de pago.
- `worker/`: el programa de Cloudflare (`src/index.js`) y su configuración (`wrangler.jsonc`): pagos, accesos, contacto y descargas.
- `equilibrio/`: fuente de «Mi mapa de equilibrio».
- `tools/build_gratis_plato.py`: crea la versión gratuita de Mi Plato a partir de `dist/plato-prueba/`.
- `docs/`: documentos del proyecto. Los de octubre describen el sistema anterior.

## Cambiar una página
1. Edite el archivo en `dist/` y haga el mismo cambio en su versión del otro idioma.
2. El menú y el pie están repetidos en todas las páginas.
3. Si cambia Mi Plato, cambie también `VERSION` en los dos archivos `sw.js`.

## Publicar
1. Guarde el cambio en la rama `main` de GitHub. Cloudflare sube una versión nueva, **sin activarla**.
2. En Cloudflare: Workers & Pages → `saludintegral` → Deployments → active esa versión al 100 %.

También se puede hacer desde la computadora, en `worker/`:

```
npm ci
npx wrangler login
npx wrangler versions upload --message "Qué cambió"
npx wrangler versions deploy ID_DE_LA_VERSION@100% --yes
```

Para volver atrás: `npx wrangler rollback ID_DE_LA_VERSION_ANTERIOR`.

## Este repositorio debe ser privado
Contiene los productos de pago. No lo haga público.
