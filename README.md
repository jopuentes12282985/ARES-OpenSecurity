# ARES-OpenSecurity

Community computer vision tools developed in Colombia. This is an initial experimental project, separate from the private ARES platform. No production code, customer data, credentials or adoption metrics are included.

## Current component

`motion.py` reports changed regions between consecutive frames in authorized local video files. It uses classical computer vision, not a trained neural network. It does not identify individuals or determine whether an intrusion occurred. No footage is stored or transmitted.

## Quick start

Use Python 3.11 and an isolated virtual environment.

```sh
python -m pip install -r requirements.txt
python motion.py --self-test
python motion.py path/to/authorized-video.mp4
```

The self-test covers static and changed synthetic frames. Real-world accuracy and performance have not been benchmarked. Lighting changes and camera movement can trigger detections; human review is required.

## Roadmap (planned)

- Configurable detection regions and improved motion filtering.
- Anonymous object counting and synthetic examples.
- Automated tests and bilingual documentation.

Contributions are welcome. Do not submit personal data, real security footage, credentials or private network details.

## Español

ARES-OpenSecurity es una iniciativa comunitaria de visión computacional y procesamiento local de video desarrollada en Colombia. Es independiente de la plataforma privada ARES.

El primer módulo detecta cambios entre fotogramas de archivos de video autorizados y reporta sus coordenadas. No identifica personas ni determina si ocurrió una intrusión. Las instrucciones anteriores permiten instalar las dependencias, ejecutar una prueba sintética y analizar un archivo de video local.

La hoja de ruta contempla regiones configurables, conteo anónimo y documentación bilingüe. Estas funciones son objetivos futuros.

## License / Licencia

MIT, for the original community files in this repository only. Third-party dependencies retain their own licenses. The separate private ARES platform is not covered.
