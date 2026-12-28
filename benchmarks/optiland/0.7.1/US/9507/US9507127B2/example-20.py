"""US9507127B2/example-20: camera lens, 7 elements, 4.84 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 4.84 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (23.0256, 0.8999, (1.5891, 61.1)),  # 1
    (3.867, 2.8, None),
    (-32.178, 3.5, (1.9037, 31.3)),
    (-10.9554, 0.2497, None),
    (17.1151, 1.9999, (1.5316, 55.5)),  # 5
    (-25.1569, 0.2, None),
    (INF, 0.7, None),  # 7: stop
    (-7.7971, 0.7999, (1.6335, 23.6)),
    (-536.5356, 0.6, None),
    (-106.2558, 2.8, (1.5316, 55.5)),  # 10
    (-7.4427, 0.1072, None),
    (6.1027, 3.75, (1.618, 63.3)),
    (-8.6584, 1.0, None),
    (-5.2196, 0.9001, (1.6335, 23.6)),
    (INF, 0.7, None),  # 15
    (INF, 0.5, (1.5168, 64.2)),
    (INF, 2.84152, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A11
    5: (-0.34462056, -9.4982896e-04, 7.3370186e-06, -4.6366274e-06, -5.965792e-08, 2.6727599e-09, 1.4224882e-09, 6.6830954e-10, -4.8396211e-11, -5.0004644e-13),
    6: (1.9217835, -1.5825758e-03, -1.3901547e-04, 1.1037934e-06, 4.1862361e-07, 8.9163299e-08, 8.2948273e-09, -1.6527371e-09, -7.1114552e-11, 9.4350576e-12),
    8: (-0.87617643, 3.0935388e-03, -2.7578617e-04, 1.0001355e-05, 1.341777e-06, 9.028515e-08, -2.2851833e-08, -1.1607085e-09, 4.7500986e-10, -4.2941805e-11),
    9: (-1.0, 5.8519061e-03, 1.9222635e-04, 2.3597332e-06, 3.0823379e-07, -2.5862029e-08, -8.9584528e-09, 1.9730039e-10, -2.9940575e-11, -8.2328969e-12),
    10: (0.0, 2.5285475e-03, 2.427812e-04, -1.56391e-05, -6.0549562e-07, -2.3912237e-08, 1.0078361e-09, -3.9629221e-11, 7.7669354e-11, -2.6311013e-12),
    11: (-1.18065972, -4.8431734e-04, -3.6703756e-05, -2.6861119e-06, -6.1418574e-08, -2.7040367e-09, -9.916536e-10, -4.5746297e-11, -1.5231667e-12, 1.3775269e-12),
    14: (-4.165964, -5.6762667e-03, -4.1750028e-06, 9.4533459e-07, -3.3335258e-07, 6.6636441e-08, 2.0591925e-08, -2.9933178e-09, 7.3823572e-11, 4.7819339e-12),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9507127B2/example-20")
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
