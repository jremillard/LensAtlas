"""US8351137B2/table-3: miniature camera lens, 3 elements, 1 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 1 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (0.543, 0.062, (1.52, 40)),  # 1
    (INF, 0.113, (1.5, 70)),
    (INF, 0.252, None),  # 3: stop
    (-0.559, 0.218, (1.52, 40)),
    (-0.412, 0.037, None),  # 5
    (1.058, 0.268, (1.52, 40)),
    (0.419, 0.32, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-1.985344, 3.9830692e-01, 7.9734491e+01, -4.2934651e+03, 1.269583e+05, -2.1636741e+06, 2.0373372e+07, -8.4342272e+07),
    4: (1.009072, 3.8627566e+00, -9.9620944e+01, 3.3191778e+03, -2.3083127e+04, -1.81668e+05, 3.0436251e+06, -1.1724432e+07),
    5: (-0.3657169, -1.3213484e+00, 4.1887818e+01, 2.4293475e+02, -1.8596716e+03, 6.5581914e+04, -7.3004887e+05, 2.1797346e+06),
    6: (-26.07048, -8.3314915e+00, 5.0785626e+01, -8.7098172e+01, -3.4610506e+02, -9.4494374e+02, 2.2733869e+04, -6.5926447e+04),
    7: (-4.562179, -4.111591e+00, 1.6799286e+01, -5.380389e+01, 7.1812073e+01, -2.4609396e+02, 1.238599e+03, -1.9430817e+03),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8351137B2/table-3")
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
