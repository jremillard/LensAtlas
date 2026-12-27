"""US9778446B2/example-2: wide-angle lens, 9 elements, 3.67 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 3.67 / 2.88

ROWS = [  # radius, thickness, (index, Abbe number)
    (19.9949, 0.6, (1.772499, 49.6)),  # 1
    (5.83, 2.8, None),
    (101.8888, 0.3, (1.882023, 37.22)),
    (8.545, 1.134, None),
    (10.0, 1.7, (1.95906, 17.47)),  # 5
    (20.9586, 13.611, None),
    (INF, 0.4, None),  # 7: stop
    (6.0879, 1.85, (1.6935, 53.2)),
    (789.6724, 0.1, None),
    (13.0285, 1.61, (1.592824, 68.63)),  # 10
    (-115.2901, 0.4, (1.688931, 31.07)),
    (4.7527, 0.743, None),
    (5.5556, 1.7, (1.497103, 81.56)),
    (-11.5803, 0.5, None),
    (-390.3287, 0.9, (1.820798, 42.71)),  # 15
    (10.0, 2.642, None),
    (55.0097, 2.0, (1.733997, 51.47)),
    (-13.7929, 3.891, None),
    (INF, 0.8, (1.516798, 64.2)),
    (INF, 0.501344, None),  # 20
]

ASPHERES = {  # surface: K, A3, A4, ... A12
    3: (0.0, -1.5363501e-04, 5.879206e-04, -6.5120668e-06, -3.1732767e-05, 5.6497972e-06, -3.4227357e-07, 1.0861575e-08, -1.1561118e-08, 2.9867554e-09, -2.2980652e-10),
    4: (0.0, -1.4324273e-04, 3.0961027e-04, 1.0481881e-04, -9.1240495e-05, 1.4766837e-05, 1.2891637e-06, -5.2232225e-07, -9.0347882e-08, 3.7812408e-08, -3.0931686e-09),
    8: (0.0, 0.0, -3.2174105e-04, 0.0, -1.9924572e-05, 0.0, 2.5658341e-06, 0.0, -3.1930641e-07, 0.0, 1.3260881e-08),
    13: (0.0, 0.0, -1.1772131e-03, 0.0, 2.4115861e-05, 0.0, -9.9095653e-06, 0.0, 1.2417114e-06, 0.0, -5.4068767e-08),
    15: (0.0, 0.0, 2.100062e-03, 0.0, -1.691847e-04, 0.0, 1.8711665e-05, 0.0, -2.0270683e-06, 0.0, 6.7867056e-08),
    16: (0.0, 0.0, 3.0324439e-03, 0.0, -1.7441006e-04, 0.0, 2.1053678e-05, 0.0, -2.6260803e-06, 0.0, 1.0441408e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9778446B2/example-2")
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
