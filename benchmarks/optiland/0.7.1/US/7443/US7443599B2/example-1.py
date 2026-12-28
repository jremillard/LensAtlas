"""US7443599B2/example-1: zoom lens, 8 elements, 11.04 mm, f/5.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 11.04 / 5.9

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    9: (0.0, -0.002017437, 0.0003292056, -0.00013486729, 7.9547726e-06),
    10: (0.0, 0.0002572514, 0.00055210656, -0.00026707073, 2.439427e-05),
    13: (0.0, 0.002908607, -0.00043441258, 0.00037963307, -4.6505203e-05),
    14: (0.0, -0.0061190375, 0.0033172416, -0.00072960722, 3.1793106e-05),
    15: (0.0, -0.0046294312, 0.0035502266, -0.00070774457, 4.2497607e-05),
    16: (0.0, 0.0016073875, 0.00011637869, 3.1835839e-05, -1.7113415e-07),
    17: (0.0, 0.0075413753, 0.00012754936, -9.3628145e-05, 1.1323149e-05),
}

ROWS = [  # radius, thickness, (index, Abbe number)
    (19.49, 0.7, (1.91048, 31.32)),  # 1
    (4.371, 1.742, None),
    (INF, 5.0, (1.91048, 31.32)),
    (INF, 0.1, None),
    (INF, 0.61, (1.53431, 48.84)),  # 5
    (6.207, 1.042, (1.93323, 20.88)),
    (13.811, 0.5, None),
    (INF, 0.01, None),  # 8: stop
    (3.629, 1.54, (1.59142, 61.25)),
    (-39.845, 0.245, None),  # 10
    (15.321, 0.61, (1.91048, 31.32)),
    (3.282, 1.799, (1.59142, 61.25)),
    (-10.094, 4.044, None),
    (-10.835, 0.7, (1.83972, 37.28)),
    (9.346, 5.892, None),  # 15
    (-54.796, 1.174, (1.60783, 28.3)),
    (-6.058, 0.3, None),
    (INF, 0.5, (1.51872, 64.2)),
    (INF, 0.3949, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US7443599B2/example-1")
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
    return lens


lens = build()
out = {"f": value(lens.paraxial.f2())}
print(json.dumps(out))
