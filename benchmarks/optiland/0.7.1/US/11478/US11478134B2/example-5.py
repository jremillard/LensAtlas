"""US11478134B2/example-5: camera lens, 45 elements, 3 mm, f/4.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 81
EPD = 3 / 4.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.59, (1.769, 64.15)),  # 1
    (INF, 0.29, None),
    (INF, 1.7, (1.80625, 40.91)),
    (1.107, 0.78, None),
    (INF, 15.7, (1.883, 40.77)),  # 5
    (-8.972, 1.98, None),
    (28.276, 2.84, (1.72047, 34.71)),
    (5.854, 3.93, (1.618, 63.33)),
    (-11.831, 7.65, None),
    (-4.314, 0.86, (1.71736, 29.52)),  # 10
    (6.261, 2.42, (1.883, 40.77)),
    (-12.841, 0.87, None),
    (19.287, 3.95, (1.7725, 49.6)),
    (211.841, 7.8, None),
    (INF, 5.45, None),  # 15
    (21.342, 32.27, (1.7725, 49.6)),
    (INF, 0.88, None),
    (27.69, 6.53, (1.497, 81.55)),
    (-8.704, 2.98, (1.7725, 49.6)),
    (-16.556, 2.84, None),  # 20
    (16.556, 2.98, (1.7725, 49.6)),
    (8.704, 6.53, (1.497, 81.55)),
    (-27.69, 0.88, None),
    (INF, 32.27, (1.7725, 49.6)),
    (-21.342, 5.45, None),  # 25
    (INF, 5.45, None),
    (21.342, 32.27, (1.7725, 49.6)),
    (INF, 0.88, None),
    (27.69, 6.53, (1.497, 81.55)),
    (-8.704, 2.98, (1.7725, 49.6)),  # 30
    (-16.556, 2.84, None),
    (16.556, 2.98, (1.7725, 49.6)),
    (8.704, 6.53, (1.497, 81.55)),
    (-27.69, 0.88, None),
    (INF, 32.27, (1.7725, 49.6)),  # 35
    (-21.342, 5.45, None),
    (INF, 5.45, None),
    (21.342, 32.27, (1.7725, 49.6)),
    (INF, 0.88, None),
    (27.69, 6.53, (1.497, 81.55)),  # 40
    (-8.704, 2.98, (1.7725, 49.6)),
    (-16.556, 2.84, None),
    (16.556, 2.98, (1.7725, 49.6)),
    (8.704, 6.53, (1.497, 81.55)),
    (-27.69, 0.88, None),  # 45
    (INF, 32.27, (1.7725, 49.6)),
    (-21.342, 5.45, None),
    (INF, 5.45, None),
    (21.342, 32.27, (1.7725, 49.6)),
    (INF, 0.88, None),  # 50
    (27.69, 6.53, (1.497, 81.55)),
    (-8.704, 2.98, (1.7725, 49.6)),
    (-16.556, 2.84, None),
    (16.556, 2.98, (1.7725, 49.6)),
    (8.704, 6.53, (1.497, 81.55)),  # 55
    (-27.69, 0.88, None),
    (INF, 32.27, (1.7725, 49.6)),
    (-21.342, 5.45, None),
    (INF, 5.45, None),
    (21.342, 32.27, (1.7725, 49.6)),  # 60
    (INF, 0.88, None),
    (27.69, 6.53, (1.497, 81.55)),
    (-8.704, 2.98, (1.7725, 49.6)),
    (-16.556, 2.84, None),
    (16.556, 2.98, (1.7725, 49.6)),  # 65
    (8.704, 6.53, (1.497, 81.55)),
    (-27.69, 0.88, None),
    (INF, 32.27, (1.7725, 49.6)),
    (-21.342, 1.03, None),
    (INF, 3.5, (1.80609, 40.93)),  # 70
    (INF, 7.0, (1.80609, 40.93)),
    (INF, 3.5, (1.80609, 40.93)),
    (INF, 0.44, None),
    (-45.208, 3.73, (1.7725, 49.6)),
    (-25.148, 6.18, None),  # 75
    (18.856, 12.76, (1.8044, 39.59)),
    (9.579, 0.74, None),
    (11.375, 14.74, (1.497, 81.55)),
    (-13.7, 2.95, (1.8044, 39.59)),
    (-15.793, 0.15, None),  # 80
    (INF, 0.15, None),  # 81: stop
    (15.793, 2.95, (1.8044, 39.59)),
    (13.7, 14.74, (1.497, 81.55)),
    (-11.375, 0.74, None),
    (-9.579, 12.76, (1.8044, 39.59)),  # 85
    (-18.856, 6.18, None),
    (25.148, 3.73, (1.7725, 49.6)),
    (45.208, 0.44, None),
    (INF, 3.09, (1.80609, 40.93)),
    (INF, 7.5, (1.80609, 40.93)),  # 90
    (INF, 3.09, (1.80609, 40.93)),
    (INF, 0.47, None),
    (INF, 1.03, (1.51633, 64.14)),
    (INF, -0.105286, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 1.726e-02, -3.0368e-03, 1.9675e-04),
    4: (-0.2024, 7.203e-03, 1.4297e-02, -5.5253e-02),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11478134B2/example-5")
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
