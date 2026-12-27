"""US12724242B2/table-5: camera lens, 8 elements, 7.681 mm, f/1.64. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 7.681 / 1.64

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -12.022, None),  # 1: stop
    (-94.999, 0.631, (1.5891, 61.25)),
    (6.523, 2.24, None),
    (29.728, 1.89, (1.7552, 27.55)),
    (145.061, 7.056, None),  # 5
    (15.372, 2.675, (1.6192, 63.85)),
    (-10.519, 0.2, None),
    (57.054, 5.252, (1.497, 81.59)),
    (-8.393, 0.05, None),
    (-11.409, 0.25, (1.7618, 26.61)),  # 10
    (18.613, 0.165, None),
    (35.218, 1.315, (1.8513, 40.1)),
    (-60.657, 1.05, None),
    (16.289, 6.796, (1.734, 51.49)),
    (23.402, 2.386, None),  # 15
    (-6.045, 0.81, (1.8467, 23.79)),
    (-8.347, 0.2, None),
    (INF, 0.9, (1.5168, 64.21)),
    (INF, 0.2, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    6: (8.1312, -5.7574e-04, -2.1811e-05, 6.0811e-07, -6.8337e-08, 1.9317e-09, -4.2359e-11, 2.4349e-13, 1.3872e-14, -1.9386e-15),
    7: (0.1829, 1.0531e-04, -1.1082e-05, 2.97e-07, -2.7739e-08, 8.6712e-10, -7.8225e-12, -3.3555e-13, -1.1628e-14, 3.3478e-16),
    12: (34.105, 5.629e-04, -3.9872e-06, -2.4854e-07, 1.4357e-08, 1.8238e-10, -4.5014e-12, -3.8498e-13, -6.2337e-15, 5.7074e-16),
    13: (-90.058, 7.1455e-04, -2.9737e-06, 1.3028e-07, 4.2945e-09, 1.1381e-10, -5.0029e-12, -2.0664e-13, -1.6728e-16, 4.7221e-16),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12724242B2/table-5")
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
