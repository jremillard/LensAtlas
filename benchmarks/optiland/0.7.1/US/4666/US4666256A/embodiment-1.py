"""US4666256A/embodiment-1: microscope objective, 12 elements, 1 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 1 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.8671, 0.758, (1.72825, 28.3)),  # 1: stop
    (-1.7331, 1.082, (1.713, 54)),
    (1.4057, 2.975, None),
    (-3.0702, 0.9475, (1.713, 54)),
    (-1.5694, 0.2274, (1.71736, 29.5)),  # 5
    (142.5109, 0.9664, (1.49782, 82.3)),
    (-2.5017, 1.137, None),
    (15.9184, 0.3411, (1.62041, 60.3)),
    (2.8716, 1.8191, (1.43388, 95.6)),
    (-2.8716, 0.2842, (1.6968, 55.6)),  # 10
    (-6.5565, 1.857, None),
    (6.4804, 2.0465, (1.43388, 95.6)),
    (-3.6523, 0.5685, (1.75692, 31.7)),
    (-5.6203, 0.0379, None),
    (4.5072, 0.8527, (1.49782, 82.3)),  # 15
    (-24.7522, 0.0758, None),
    (1.9995, 0.9475, (1.713, 54)),
    (2.831, 1.6683, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US4666256A/embodiment-1")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == STOP,
        )
    lens.surfaces.add(index=len(ROWS) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


lens = build()
out = {"f": value(lens.paraxial.f2())}
print(json.dumps(out))
