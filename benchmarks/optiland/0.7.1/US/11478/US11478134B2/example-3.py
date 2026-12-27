"""US11478134B2/example-3: camera lens, 44 elements, 3 mm, f/5.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 76
EPD = 3 / 5.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.52, (1.769, 64.15)),  # 1
    (INF, 0.26, None),
    (INF, 1.57, (1.8061, 40.93)),
    (0.985, 0.7, None),
    (INF, 13.98, (1.883, 40.77)),  # 5
    (-7.983, 1.77, None),
    (25.16, 2.53, (1.72047, 34.7)),
    (5.209, 3.5, (1.618, 63.33)),
    (-10.527, 6.81, None),
    (-3.838, 0.77, (1.71736, 29.52)),  # 10
    (5.571, 2.16, (1.883, 40.77)),
    (-11.426, 0.77, None),
    (17.161, 3.51, (1.7725, 49.6)),
    (188.495, 6.94, None),
    (INF, 4.85, None),  # 15
    (18.987, 28.71, (1.7725, 49.6)),
    (INF, 0.78, None),
    (24.668, 5.81, (1.497, 81.55)),
    (-7.75, 2.65, (1.7725, 49.6)),
    (-14.732, 2.52, None),  # 20
    (14.732, 2.65, (1.7725, 49.6)),
    (7.75, 5.81, (1.497, 81.55)),
    (-24.668, 0.78, None),
    (INF, 28.71, (1.7725, 49.6)),
    (-18.987, 4.85, None),  # 25
    (INF, 4.85, None),
    (18.987, 28.71, (1.7725, 49.6)),
    (INF, 0.78, None),
    (24.668, 5.81, (1.497, 81.55)),
    (-7.75, 2.65, (1.7725, 49.6)),  # 30
    (-14.732, 2.52, None),
    (14.732, 2.65, (1.7725, 49.6)),
    (7.75, 5.81, (1.497, 81.55)),
    (-24.668, 0.78, None),
    (INF, 28.71, (1.7725, 49.6)),  # 35
    (-18.987, 4.85, None),
    (INF, 4.85, None),
    (18.987, 28.71, (1.7725, 49.6)),
    (INF, 0.78, None),
    (24.668, 5.81, (1.497, 81.55)),  # 40
    (-7.75, 2.65, (1.7725, 49.6)),
    (-14.732, 2.52, None),
    (14.732, 2.65, (1.7725, 49.6)),
    (7.75, 5.81, (1.497, 81.55)),
    (-24.668, 0.78, None),  # 45
    (INF, 28.71, (1.7725, 49.6)),
    (-18.987, 4.85, None),
    (INF, 4.85, None),
    (18.987, 28.71, (1.7725, 49.6)),
    (INF, 0.78, None),  # 50
    (24.668, 5.81, (1.497, 81.55)),
    (-7.75, 2.65, (1.7725, 49.6)),
    (-14.732, 2.52, None),
    (14.732, 2.65, (1.7725, 49.6)),
    (7.75, 5.81, (1.497, 81.55)),  # 55
    (-24.668, 0.78, None),
    (INF, 28.71, (1.7725, 49.6)),
    (-18.987, 4.85, None),
    (INF, 4.85, None),
    (18.987, 28.71, (1.7725, 49.6)),  # 60
    (INF, 0.78, None),
    (24.668, 5.81, (1.497, 81.55)),
    (-7.75, 2.65, (1.7725, 49.6)),
    (-14.732, 2.52, None),
    (14.732, 2.65, (1.7725, 49.6)),  # 65
    (7.75, 5.81, (1.497, 81.55)),
    (-24.668, 0.78, None),
    (INF, 28.71, (1.7725, 49.6)),
    (-18.987, 4.85, None),
    (INF, 4.63, None),  # 70
    (19.01, 28.82, (1.7725, 49.6)),
    (INF, 0.88, None),
    (24.958, 5.9, (1.497, 81.55)),
    (-7.765, 2.67, (1.7725, 49.6)),
    (-14.809, 2.86, None),  # 75
    (INF, 0.76, None),  # 76: stop
    (INF, 2.62, (1.8061, 40.93)),
    (INF, 6.7, (1.8061, 40.93)),
    (INF, 2.62, (1.8061, 40.93)),
    (INF, 1.44, None),  # 80
    (INF, 3.93, (1.8061, 40.93)),
    (INF, 5.7, (1.8061, 40.93)),
    (INF, 3.93, (1.8061, 40.93)),
    (INF, 1.31, None),
    (27.692, 3.28, (1.497, 81.55)),  # 85
    (-40.68, 0.13, None),
    (13.516, 8.56, (1.497, 81.55)),
    (29.845, 1.16, None),
    (-36.756, 1.31, (1.8, 30.13)),
    (7.368, 4.04, None),  # 90
    (22.834, 6.56, (1.83481, 42.71)),
    (-14.2, 10.77, None),
    (INF, 0.98, (1.52113, 66.54)),
    (INF, 1.21, None),
    (INF, 0.69, (1.51633, 64.14)),  # 95
    (INF, -0.114698, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 2.503e-02, -5.6163e-03, 5.5411e-04),
    4: (-0.9151, 1.431e-01, -2.579e-02, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11478134B2/example-3")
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
