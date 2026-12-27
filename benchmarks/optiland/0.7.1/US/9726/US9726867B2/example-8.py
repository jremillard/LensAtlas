"""US9726867B2/example-8: wide-angle lens, 10 elements, 4.2 mm, f/1.62. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10
EPD = 4.2 / 1.62

ROWS = [  # radius, thickness, (index, Abbe number)
    (57.1018, 1.2042, (1.58313, 59.38)),  # 1
    (11.8243, 5.8854, None),
    (95.2043, 1.1119, (1.62041, 60.29)),
    (13.3171, 8.2226, None),
    (-61.3749, 3.2742, (1.59522, 67.74)),  # 5
    (14.156, 4.0787, (1.7495, 35.28)),
    (-33.8617, 0.2679, None),
    (-24.9566, 0.8264, (1.717, 47.92)),
    (-2495.7151, 14.4447, None),
    (INF, 8.2572, None),  # 10: stop
    (13.1377, 3.3664, (1.497, 81.61)),
    (-56.8483, 0.9131, None),
    (-392.7156, 0.7789, (1.48749, 70.23)),
    (9.0, 5.797, (1.497, 81.54)),
    (-14.2339, 0.3713, None),  # 15
    (37.8029, 0.9975, (1.72047, 34.71)),
    (7.4369, 4.6759, (1.497, 81.54)),
    (-68.3241, 7.1084, None),
    (INF, 1.0, (1.51633, 64.14)),
    (INF, 4.5555, None),  # 20
]

ASPHERES = {  # surface: K, A4, A5, ... A10
    11: (0.4893357, 6.3727187e-06, -4.8150292e-05, 9.992508e-06, -4.454298e-07, -5.418094e-08, -6.0591443e-09, 9.7922643e-10),
    12: (-21.202093, 2.4173847e-04, -5.2494072e-05, 1.0419921e-05, 2.8188904e-08, -1.3134799e-07, -5.1844241e-09, 1.4196949e-09),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9726867B2/example-8")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
        extra = {
            "surface_type": "odd_asphere",
            "conic": conic,
            "coefficients": [0.0, 0.0, 0.0, *terms],  # starts with r^1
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
