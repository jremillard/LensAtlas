"""US12535655B2/example-5: microscope objective, 14 elements, 179.66 mm, NA 0.03. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5461  # um
STOP = 1  # not given in the patent
EPD = 10.7796

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (0.9142, -0.008632, 0.001054, 0.0, 0.0),
    14: (-10.0, -0.0055712, 0.00028766, 0.0, 0.0),
    19: (-4.0935, 0.00010362, -2.8212e-07, 0.0, 0.0),
    20: (0.5413, 8.2327e-05, 2.1913e-07, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (7.504, 4.12, 1.43985),  # 1
    (-174.307, 0.45, None),
    (8.276, 3.72, 1.43985),
    (-9.191, 0.7, 1.88815),
    (27.255, 3.36, None),  # 5
    (-7.556, 0.7, 1.88815),
    (6.695, 1.75, 1.67765),
    (-5.255, 0.21, None),
    (540.694, 1.71, 1.69417),
    (-3.1, 0.7, 1.88815),  # 10
    (2.857, 2.08, 1.59667),
    (-29.244, 1.2, None),
    (16.342, 1.0, 1.48915),
    (5.244, 0.23, None),
    (20.0, 2.19, 1.59911),  # 15
    (-3.119, 0.7, 1.88815),
    (10.511, 0.98, 1.57829),
    (3193.244, 12.32, None),
    (-34.38, 3.1, 1.51977),
    (-18.182, 0.2, None),  # 20
    (-83.9, 4.62, 1.88815),
    (-22.0, 3.0, None),
    (INF, 0.17, 1.52321),
    (INF, 3.20678, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF, first=1):  # first: number in the lens
    lens = Optic("US12535655B2/example-5")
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
out["fg1"] = value(build(ROWS[18:22], first=19).paraxial.f2())
out["fg2"] = value(build(ROWS[12:18], first=13).paraxial.f2())
out["fg3"] = value(build(ROWS[5:12], first=6).paraxial.f2())
out["fg4"] = value(build(ROWS[0:5]).paraxial.f2())
print(json.dumps(out))
