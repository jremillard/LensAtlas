"""US9507127B2/example-17: camera lens, 7 elements, 4.76 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 4.76 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (23.0007, 1.0546, (1.5891, 61.1)),  # 1
    (3.9005, 2.5843, None),
    (-15.0634, 3.4999, (1.9037, 31.3)),
    (-8.7725, 0.3, None),
    (17.2957, 2.7, (1.5316, 55.5)),  # 5
    (-11.8924, 0.2, None),
    (INF, 0.7498, None),  # 7: stop
    (-5.0235, 1.0, (1.6335, 23.6)),
    (-16.8231, 0.59, None),
    (-267.0415, 2.9925, (1.5316, 55.5)),  # 10
    (-8.1372, 0.1072, None),
    (6.5086, 3.75, (1.5891, 61.1)),
    (-8.0207, 0.9221, None),
    (-5.5998, 0.8502, (1.6335, 23.6)),
    (INF, 0.7, None),  # 15
    (INF, 0.5, (1.5168, 64.2)),
    (INF, 2.68161, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A11
    5: (0.0173158, -7.7815906e-04, 3.3528541e-06, -3.7284573e-06, -4.7668574e-08, 2.1446197e-09, 1.4207732e-09, 7.3117295e-10, -4.9543863e-11, -6.5135012e-13),
    6: (0.2266417, -1.3664459e-04, -1.015289e-04, -6.95661e-08, 4.516524e-07, 9.7363078e-08, 9.1861669e-09, -1.6573302e-09, -7.8632128e-11, 9.3857461e-12),
    8: (-2.1334246, 6.9612534e-03, -3.6910213e-04, 9.4549523e-06, 1.3840763e-06, 9.6156655e-08, -2.2341728e-08, -1.0712261e-09, 4.7216424e-10, -4.2953847e-11),
    9: (-1.0, 8.5746123e-03, 2.301445e-04, 1.4986405e-06, 2.9270849e-07, -2.8393121e-08, -9.1585147e-09, 2.4187792e-10, -1.6925774e-11, -8.1139623e-12),
    10: (0.0, 1.8854236e-03, 3.293568e-04, -1.6818575e-05, -4.879935e-07, -2.5404792e-08, 8.9026158e-10, -4.4499197e-11, 7.6347764e-11, -2.2926178e-12),
    11: (-1.23343205, -6.1902814e-04, -5.8954493e-05, -7.5472047e-07, 6.2055094e-09, -2.4272251e-09, -9.5535688e-10, -4.5057366e-11, -1.8450392e-12, 1.2968772e-12),
    14: (-2.188074, -4.1569538e-03, -5.3601859e-05, -2.100925e-06, -4.8914875e-07, 5.7117921e-08, 2.1857391e-08, -2.5727061e-09, 8.5982306e-11, -6.1070801e-13),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9507127B2/example-17")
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
