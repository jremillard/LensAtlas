"""US9507127B2/example-25: camera lens, 7 elements, 4.89 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 4.89 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (23.8595, 0.9, (1.7725, 49.6)),  # 1
    (4.5611, 2.2, None),
    (-543.6043, 3.3, (1.9037, 31.3)),
    (-11.0351, 0.3, None),
    (23.3135, 3.45, (1.5316, 55.5)),  # 5
    (-11.0641, 0.2, None),
    (INF, 0.7498, None),  # 7: stop
    (-8.2607, 0.8, (1.6335, 23.6)),
    (13.9037, 0.6, None),
    (201.407, 3.0, (1.5316, 55.5)),  # 10
    (-5.7446, 0.1072, None),
    (5.8682, 3.5, (1.618, 63.3)),
    (-13.9555, 1.1892, None),
    (-5.6218, 0.8502, (1.6335, 23.6)),
    (INF, 0.7, None),  # 15
    (INF, 0.5, (1.5168, 64.2)),
    (INF, 1.93081, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A11
    5: (0.0, -2.7516011e-04, -7.5689107e-04, 7.3787891e-05, -1.6934826e-05, -7.3632864e-06, 2.4171049e-06, 0.0, 0.0, 0.0),
    6: (0.0, -9.5424232e-04, 7.855948e-04, -4.0253783e-04, -6.8603869e-05, -1.7203147e-05, 8.0424156e-06, 0.0, 0.0, 0.0),
    8: (0.0, -5.7534493e-05, 3.6061283e-03, -8.4561334e-04, -4.1124628e-05, -4.5785791e-05, -2.7378302e-05, 8.2777428e-06, 0.0, 0.0),
    9: (0.0, 5.1068479e-04, 7.8521547e-05, 7.2023583e-04, 1.2133876e-05, 4.0251759e-05, -5.2569674e-06, 0.0, 0.0, 0.0),
    10: (0.0, 2.0387372e-03, -4.9927201e-03, 2.4212999e-03, -9.4764774e-04, 5.9440378e-04, -1.37724e-04, 1.4818485e-05, -1.0312603e-06, -7.6678314e-09),
    11: (0.0, 4.5682005e-03, -8.6473971e-03, 5.6616035e-03, -9.1251068e-04, -6.9092561e-04, 2.3036896e-04, 6.4552659e-05, -3.8686524e-05, 4.7752614e-06),
    14: (-2.3117516, -3.4185577e-04, -2.0424027e-03, -5.7604622e-04, 1.7293141e-04, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9507127B2/example-25")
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
