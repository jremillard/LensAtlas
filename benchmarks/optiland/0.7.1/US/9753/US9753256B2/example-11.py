"""US9753256B2/example-11: camera lens, 6 elements, 9.87 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 9.87 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (9.3238, 1.70002, (1.5891, 61.1)),  # 1
    (5.5988, 1.50007, None),
    (-5000.1, 2.25042, (1.618, 63.3)),
    (-13.036, 0.10001, None),
    (5.4663, 2.50046, (1.8061, 40.9)),  # 5
    (15.2528, 0.70092, None),
    (INF, 0.29998, None),  # 7: stop
    (-68.2671, 0.70019, (1.9229, 18.9)),
    (5.3069, 0.80022, None),
    (-12.0037, 2.90042, (1.883, 40.8)),  # 10
    (-7.0314, 0.10004, None),
    (8.2763, 2.29998, (1.618, 63.3)),
    (-80.0, 5.0, None),
    (INF, 0.4, (1.5168, 64.2)),
    (INF, 0.23314, None),  # 15
]

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8
    5: (-1.0, -7.331349e-04, 1.9417616e-03, -1.021513e-03, 4.998467e-04, -1.2703749e-04, 1.4913582e-05),
    6: (-1.0, -1.7675754e-03, 3.2721791e-03, -3.3779271e-03, 1.7785016e-03, -4.8776398e-04, 5.7019364e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9753256B2/example-11")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
        extra = {
            "surface_type": "odd_asphere",
            "conic": conic,
            "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
