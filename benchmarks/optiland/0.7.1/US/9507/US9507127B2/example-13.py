"""US9507127B2/example-13: camera lens, 7 elements, 4.85 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 4.85 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (19.0767, 0.9, (1.58913, 61.1)),  # 1
    (3.8767, 2.8, None),
    (-14.9165, 3.5, (1.90366, 31.3)),
    (-7.9821, 0.3, None),
    (8.9319, 2.4719, (1.53158, 55.5)),  # 5
    (-19.4733, 0.2, None),
    (INF, 0.7121, None),  # 7: stop
    (-5.6092, 0.8, (1.6335, 23.6)),
    (10.7264, 0.6, None),
    (14.1265, 2.8, (1.53158, 55.5)),  # 10
    (-7.6775, 0.1072, None),
    (6.2949, 3.75, (1.58913, 61.1)),
    (-10.719, 0.8799, None),
    (-9.3658, 0.8503, (1.6335, 23.6)),
    (INF, 0.7, None),  # 15
    (INF, 0.5, (1.5168, 64.2)),
    (INF, 2.6497, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A11
    5: (-1.6575034, -8.9495999e-04, -8.2737678e-05, -6.5386728e-06, -1.8140859e-07, 1.0412275e-08, 2.0288337e-09, 6.3022772e-10, -7.1532671e-11, 8.3743476e-13),
    6: (32.927014, 2.1528879e-03, -6.0881532e-04, 1.9726718e-05, 3.3610736e-07, 9.4026874e-08, 1.0770156e-08, -1.5882368e-09, -3.9092328e-11, 4.8933968e-12),
    8: (-13.589367, 4.1122567e-03, -4.1957196e-04, 3.6683667e-06, 1.3058744e-06, 8.2926735e-08, -2.4691888e-08, -1.0241661e-09, 6.0802052e-10, -4.6108927e-11),
    9: (-1.0, -9.285268e-04, 5.910642e-04, -1.3505197e-05, -1.6490412e-08, -6.5279093e-08, -7.9294268e-09, 1.4589556e-09, 1.1576128e-10, -1.6068907e-11),
    10: (0.0, -1.1118621e-02, 1.1534105e-03, -5.3518559e-05, 1.9124729e-06, -3.267044e-08, -3.9115857e-11, -1.3707878e-10, 1.5049943e-10, -8.9208625e-13),
    11: (1.2998481, -8.5075838e-04, -2.4305063e-05, 6.8191949e-06, -3.9498819e-07, -2.2528855e-09, -8.9173614e-10, -5.5444904e-11, -4.1476137e-12, 1.2251155e-12),
    14: (6.0406344, -7.6940529e-04, 5.895943e-05, -1.6600756e-07, -1.8870815e-07, 7.6746246e-08, 1.5664395e-08, -3.2512148e-09, -2.0391678e-11, 1.8844967e-11),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9507127B2/example-13")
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
