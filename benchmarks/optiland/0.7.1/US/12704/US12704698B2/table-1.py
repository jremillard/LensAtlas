"""US12704698B2/table-1: wide-angle lens, 5 elements, 4 mm, f/1.61. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5  # not given in the patent
EPD = 4 / 1.61

ROWS = [  # radius, thickness, (index, Abbe number)
    (15.707, 1.0, (1.545, 56.003)),  # 1
    (3.044, 4.603, None),
    (-10.542, 3.502, (1.64, 23.529)),
    (-7.129, 1.574, None),
    (INF, 0.231, None),  # 5: stop
    (10.548, 2.949, (1.545, 56.003)),
    (-6.983, 1.603, None),
    (-9.438, 0.798, (1.661, 20.373)),
    (5.821, 0.238, None),
    (8.706, 3.748, (1.729, 54.041)),  # 10
    (-6.005, 1.0, None),
    (INF, 0.4, (1.517, 64.167)),
    (INF, 4.956, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -1.1153e-03, 1.8662e-05, -1.5608e-07, 5.7705e-10),
    2: (-1.1083, 1.6804e-03, -2.0942e-05, -6.419e-07, -1.554e-08),
    3: (0.0, -2.4535e-04, -3.5477e-05, -5.1714e-06, 2.4256e-07),
    4: (0.0, 1.7787e-03, -1.2103e-04, 5.3616e-06, -6.2507e-08),
    6: (0.0, 2.9194e-03, -1.9054e-04, 1.2365e-05, -5.66e-07),
    7: (0.0, 2.6132e-03, -2.4744e-04, 1.6245e-05, -7.1955e-07),
    8: (0.0, -4.1119e-03, -1.4316e-04, 1.1572e-05, -4.1174e-07),
    9: (0.0, -6.3071e-03, 3.3489e-04, -1.3192e-05, 1.851e-07),
    10: (0.0, -1.6459e-03, 8.4131e-05, -2.8533e-06, 5.1154e-08),
    11: (0.0, 6.4017e-04, 1.3554e-05, 4.46e-07, 4.0801e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12704698B2/table-1")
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
