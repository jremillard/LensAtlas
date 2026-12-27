"""US11143836B2/example-1: wide-angle lens, 11 elements, 7.54 mm, f/3.58. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 7.54 / 3.58

ROWS = [  # radius, thickness, (index, Abbe number)
    (29.4169, 1.25, (1.497, 81.61)),  # 1
    (22.56, 0.95, None),
    (22.7094, 1.269, (1.497, 81.61)),
    (8.1063, 5.445, None),
    (74.1814, 1.269, (1.497, 81.61)),  # 5
    (8.7017, 4.19, None),
    (14.2495, 1.363, (1.95375, 32.32)),
    (20.5557, 11.339, None),
    (11.2431, 3.047, (1.59201, 67.02)),
    (-57.3557, 0.0, None),  # 10
    (INF, 2.976, None),  # 11: stop
    (-75.0514, 0.8, (1.755201, 27.5795)),
    (7.3021, 3.415, (1.497, 81.61)),
    (-14.6233, 0.431, None),
    (14.5424, 2.062, (1.92286, 20.88)),  # 15
    (-13.5782, 0.1, None),
    (-19.1441, 1.256, (1.497, 81.61)),
    (-9.2012, 0.9, (1.84666, 23.78)),
    (10.424, 2.28, None),
    (21.9579, 1.869, (1.59201, 67.02)),  # 20
    (-80.0, 8.788, None),
    (INF, 0.020401, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -1.59777e-05, 3.95992e-07, -5.93608e-09, 6.2608e-12),
    6: (0.0, -1.80789e-04, -2.49179e-06, 8.78091e-09, -8.01188e-10),
    9: (0.0, 1.14409e-05, 1.0827e-06, 1.5449e-07, 0.0),
    10: (0.0, 2.24748e-04, 2.44633e-06, 2.5133e-07, 0.0),
    20: (0.0, 1.60635e-04, 1.12852e-06, 4.45422e-08, 0.0),
    21: (0.0, 2.24457e-04, 2.14617e-07, 7.22202e-08, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11143836B2/example-1")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
        extra = {
            "surface_type": "even_asphere",
            "conic": conic,
            "coefficients": [0.0, *terms],  # starts with r^2
        }
    lens.surfaces.add(
        index=i,
        radius=radius,
        thickness=thickness,
        material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
        is_stop=i == STOP,
        **extra,
    )
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("EPD", EPD)
lens.fields.set_type("angle")
lens.fields.add(y=0)
lens.wavelengths.add(WAVELENGTH, is_primary=True)


out = {"f": value(lens.paraxial.f2())}
print(json.dumps(out))
