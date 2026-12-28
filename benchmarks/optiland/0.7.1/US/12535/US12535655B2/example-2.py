"""US12535655B2/example-2: microscope objective, 13 elements, 143.68 mm, NA 0.039. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5461  # um
STOP = 1  # not given in the patent
EPD = 11.207

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, -0.00010692, -1.2642e-06, -1.027e-08, 0.0),
    5: (0.0, 9.4556e-05, -9.3031e-07, 4.8606e-09, 0.0),
    16: (0.0, 0.00054503, 5.1281e-06, -7.8971e-08, 0.0),
    17: (0.0, 0.00037484, 3.0582e-06, -1.0117e-07, 5.3883e-10),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (9.22, 4.36, 1.43985),  # 1
    (-17.83, 0.7, 1.88815),
    (71.094, 0.2, None),
    (10.131, 3.22, 1.58547),
    (-22.986, 3.39, None),  # 5
    (-21.127, 0.6, 1.83945),
    (4.775, 2.9, 1.59667),
    (-8.344, 0.2, None),
    (-13.701, 0.6, 1.88815),
    (4.4, 3.8, 1.59667),  # 10
    (-3.638, 0.65, 1.82017),
    (-42.479, 6.64, None),
    (-19.999, 0.95, 1.8976),
    (7.5, 2.7, 1.67765),
    (-69.025, 2.1, None),  # 15
    (-9.336, 1.5, 1.81078),
    (-22.5, 5.0, None),
    (-28.171, 2.4, 1.82017),
    (-15.738, 0.2, None),
    (-30.523, 4.0, 1.82017),  # 20
    (-14.428, 3.1, None),
    (INF, 0.17, 1.52626),
    (INF, -0.00805, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF, first=1):  # first: number in the lens
    lens = Optic("US12535655B2/example-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(rows, start=1):
        extra = {}
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^2
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(rows)),
            **extra,
        )
    lens.surfaces.add(index=len(rows) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


lens = build(ROWS)
out = {}
out["f"] = value(lens.paraxial.f2())
out["fg1"] = value(build(ROWS[17:21], first=18).paraxial.f2())
out["fg2"] = value(build(ROWS[12:17], first=13).paraxial.f2())
out["fg3"] = value(build(ROWS[5:12], first=6).paraxial.f2())
out["fg4"] = value(build(ROWS[0:5]).paraxial.f2())
print(json.dumps(out))
