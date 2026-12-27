"""US9753248B2/example-7: camera lens, 5 elements, 4.63 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 4.63 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (18.001, 1.0, (1.755, 52.3)),  # 1
    (3.0793, 2.1, None),
    (7.0079, 3.82, (1.83481, 42.7)),
    (-6.4679, -0.1, None),
    (INF, 1.9999, None),  # 5: stop
    (-2.5212, 0.75, (1.63355, 23.6)),
    (5.6785, 0.1833, None),
    (4.2116, 1.756, (1.53159, 55.4)),
    (-6.3035, 0.2285, None),
    (3.5504, 1.7801, (1.53159, 55.4)),  # 10
    (INF, 4.5, None),
    (INF, 1.1, (1.5168, 64.2)),
    (INF, 0.0752, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A10
    6: (-1.0, -7.0064335e-03, 1.1086219e-02, 6.4929591e-04, -1.0343992e-03, -2.5257028e-04, 1.1206013e-04, 5.7778619e-05, -3.2184804e-05),
    7: (-1.0, -1.7780435e-02, -9.0156893e-04, 2.2051457e-03, -1.783632e-04, 7.5186035e-05, -1.5953957e-04, 7.7273291e-05, -1.4400348e-05),
    8: (-4.1504, -1.1035257e-02, 4.9965325e-03, -3.5864144e-04, -1.8951648e-04, -8.7447815e-05, 1.5592921e-05, 4.8136569e-05, -1.4509871e-05),
    9: (0.2275186, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (-1.0, -9.0705078e-04, -7.6494641e-03, 1.1086861e-03, 3.328357e-04, -1.2479688e-04, 9.961112e-06, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9753248B2/example-7")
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
