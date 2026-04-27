**RESULTADOS**
-Para 10**6 iteraciones

Ejecución secuencial finalizó en 0.21 segundos
Concurrencia (threading) finalizó en 0.19 segundos
Paralelismo (multiprocessing) finalizó en 0.23 segundos

-Para 10**7

Ejecución secuencial finalizó en 2.03 segundos
Concurrencia (threading) finalizó en 1.91 segundos
Paralelismo (multiprocessing) finalizó en 1.25 segundos

-Para 10**8
Ejecución secuencial finalizó en 18.31 segundos
Concurrencia (threading) finalizó en 17.93 segundos
Paralelismo (multiprocessing) finalizó en 10.24 segundos

1. Explique la diferencia entre concurrencia y paralelismo en términos de ejecución de tareas
y uso del hardware.
En la concurrencia las tareas se ejecutan una a una poco a poco usando el mismo procesador, a diferencia que el paralelismo que ejecuta al mismo tiempo varias tareas usando diferentes nucleos.

2. ¿Por qué el uso de threading en Python no mejora significativamente el rendimiento en
tareas intensivas en CPU?

Porque en otros lenguajes de programación se pueden usar los "apuntadores" en los que guardan específicamente en un espacio de la memoria las variables y así no gastar memoria en buscar los datos, además de que hay muchas tareas ejecutandose en el programa. Hay una limitacion, que son los recursos de la pc.

3. Analice los resultados del experimento: ¿por qué el enfoque multiprocessing es más lento
con cargas pequeñas pero más eficiente con cargas grandes?

La concurrencia en iteraciones pequeñas es más rapida y el paralelismo con iteraciones grandes se demora menos. El multiprocessing es mas lento con cargas comparado a los otros porque en realidad está dividiendo las mismas tareas pero con menos iteraciones, pero cuando ya aumentan las iteraciones la concurrencia se demora mas. 

4. ¿En qué tipo de aplicaciones reales sería más adecuado utilizar hilos y en cuáles procesos?
Justifique su respuesta.
En aplicaciones que requieren algún tipo de espera, como transacciones, envíos, etc o también operaciones de caja. Porque unas necesitan una espera pequeña, porque el cliente no podría acceder a los servicios de manera inmediata o rápida y los de caja 
5. ¿Qué ocurriría si se elimina el uso de join() en la ejecución de hilos o procesos? Explique
el impacto en el flujo del programa.

Las tareas que se estaban realizando al mismo tiempo no se unirían y por lo tanto no se terminarían de ejecutar, entonces no terminaría haciendo nada.