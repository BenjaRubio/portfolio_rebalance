

## Análisis y solución

Para llegar a la solución, partí creando un sistema de ecuaciones a partir de la información disponible, y con ello analicé el proceso de rebalanceo, paso a paso.

Definí:\
$V$ = valor total del portafolio\
$\alpha_i$ = porcentaje que representa el valor del stock $i$ sobre el total del portafolio\
$x_i$ = cantidad del stock $i$ en el portafolio\
$p_i$ = valor del stock $i$\
$v_i$ = valor del stock $i$ en el portafolio

Con lo que se llega a las siguientes igualdades:
$$
V = \sum_i{v_i}
$$
$$
\sum_i{\alpha_i} = 1
$$
$$
v_i = x_i p_i \space \space \forall i
$$
$$
\alpha_i V = v_i \space \space \forall i 
$$

Así, la cantidad de cada stock sería
$$
x_i = \frac{\alpha_i V}{p_i} \space \space \forall i
$$

Luego, consulté con un LLM, ya que no tenía del todo claro que significaba exactamente rebalancear el portafolio, por lo que quería saber si mi supuesto sobre qué variables cambiaban y cuáles se mantenían constante ante un cambio de precio de los stocks era correcto. Adjunto conversación: https://claude.ai/share/68bf8ee0-01ac-4a4a-acb4-ef7b41f4a48f

Continuando con el análisis, suponiendo un portafolio inicialmente balanceado, al tener una actualización de precios donde el precio de cada stock $i$ pasa a ser $p_i'$, pero las cantidades aún no se ajustan, el portafolio pasa a tener un valor $V'$, donde:

$$
V' = \sum_i{x_i p_i'}
$$

Así, tendremos también distintos valores para $\alpha$, pero lo que nos importa es alcanzar el $\alpha$ objetivo manteniendo el nuevo valor del portafolio. Por lo tanto, las nuevas cantidades $x_i'$ se rigen por:

$$
\alpha_i V' = x_i' p_i' \space \space \forall i
$$
$$
x_i' = \frac{\alpha_i V'}{p_i'} \space \space \forall i
$$

Finalmente,  la cantidad a transar de cada stock $i$ es:

$$
\Delta x_i = x_i' - x_i
$$

Si
$\Delta x_i > 0$, se debe comprar $\Delta x_i$ unidades del stock $i$, o un valor de $\Delta x_i p_i'$.\
Si $\Delta x_i < 0$, se debe vender $\Delta x_i$ unidades del stock $i$, o un valor de $\Delta x_i p_i'$.\
Si $\Delta x_i = 0$, no se debe transar el stock $i$.

## Supuestos

- Para el portafolio se conocen las cantidades de cada stock que lo compone, así como su peso esperado (_allocation_).
- Se indica que el método de rebalanceo debe indicar qué stocks se deben comprar y vender para mantener un portafolio balanceado, pero no balancearlo, de modo que se supone existen otros métodos que se encargarían de ello.