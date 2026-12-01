/* Platos con foto (catálogo de referencia). [id, cocinas, etiquetas que el nombre no revela, minutos aproximados de preparación y cocción, comida].
   Etiqueta = ingrediente tradicional o visible en la foto que define el plato; los opcionales o sustituibles no se etiquetan (la receta se escribe según las restricciones y luego se valida).
   Comida = en qué momento del día se sirve normalmente: "desayuno", "almuerzo", "cena" (puede llevar más de una).
   La foto es app/img/platos/<id>.webp */
const PLATOS = [
  ["albondigas-res-tomate", ["mediterranea"], ["huevo", "trigo"], 45, ["almuerzo", "cena"]],
  ["americano-bbq-ribs", ["estadounidense"], ["carne"], 150, ["almuerzo", "cena"]],
  ["arroz-coco-frijoles", ["caribena"], [], 45, ["almuerzo", "cena"]],
  ["bowl-frijoles-negros-maiz", ["mexicana"], [], 25, ["almuerzo", "cena"]],
  ["casado-costarricense", ["costarricense"], ["carne", "ave", "pescado"], 60, ["almuerzo"]],
  ["crema-tomate-albahaca", ["italiana"], [], 30, ["almuerzo", "cena"]],
  ["curry-garbanzos-coco", ["india"], [], 35, ["almuerzo", "cena"]],
  ["ensalada-mediterranea-garbanzos", ["mediterranea"], [], 15, ["almuerzo", "cena"]],
  ["ensalada-pepino-tomate", ["mediterranea"], [], 10, ["almuerzo", "cena"]],
  ["ensalada-pollo", ["estadounidense"], [], 25, ["almuerzo", "cena"]],
  ["ensalada-tropical-mango-aguacate", ["caribena"], [], 15, ["almuerzo", "cena"]],
  ["espagueti-integral-vegetales", ["italiana"], [], 25, ["almuerzo", "cena"]],
  ["mexicano-pozole", ["mexicana"], ["carne"], 120, ["almuerzo", "cena"]],
  ["omelette-vegetales", ["mediterranea"], ["huevo", "leche"], 15, ["desayuno", "cena"]],
  ["picadillo-chayote", ["costarricense"], ["carne"], 30, ["almuerzo", "cena"]],
  ["sushi-pescado", ["japonesa"], ["pescado", "soya", "sesamo"], 45, ["almuerzo", "cena"]],
  ["tacos-frijoles", ["mexicana"], [], 20, ["almuerzo", "cena"]],
  ["huevos-revueltos-vegetales", ["costarricense"], [], 15, ["desayuno"]],
  ["tortillas-maiz-frijoles-aguacate", ["costarricense"], [], 15, ["desayuno", "cena"]],
  ["salmon-plancha-esparragos", ["estadounidense"], [], 30, ["almuerzo", "cena"]],
  ["huevos-tomate-espinaca", ["estadounidense"], [], 25, ["desayuno", "cena"]],
  ["avena-canela-manzana", ["mexicana"], [], 15, ["desayuno"]],
  ["sopa-huevo-maiz", ["china"], [], 15, ["almuerzo", "cena"]],
  ["brocoli-ajo-arroz", ["china"], [], 20, ["almuerzo", "cena"]],
  ["bok-choy-hongos", ["china"], [], 15, ["almuerzo", "cena"]],
  ["tortilla-huevo-vegetales-china", ["china"], [], 15, ["desayuno", "cena"]],
  ["frittata-vegetales", ["italiana"], ["huevo"], 25, ["desayuno", "almuerzo", "cena"]],
  ["ensalada-arroz-italiana", ["italiana"], [], 20, ["almuerzo", "cena"]],
  ["batido-bowl-mango-coco", ["caribena"], [], 10, ["desayuno"]],
  ["ensalada-pina-pollo", ["caribena"], [], 20, ["almuerzo", "cena"]],
  ["chilla-garbanzo", ["india"], [], 25, ["desayuno"]],
  ["paneer-vegetales", ["india"], [], 30, ["almuerzo", "cena"]],
  ["ensalada-kachumber", ["india"], [], 10, ["almuerzo", "cena"]],
  ["onigiri-vegetales", ["japonesa"], [], 20, ["almuerzo", "cena"]],
  ["sopa-miso-tofu", ["japonesa"], [], 15, ["desayuno", "almuerzo", "cena"]],
  ["yasai-itame", ["japonesa"], [], 15, ["almuerzo", "cena"]]
];
if (typeof module !== 'undefined') module.exports = PLATOS; else window.MPI_PLATOS = PLATOS;
