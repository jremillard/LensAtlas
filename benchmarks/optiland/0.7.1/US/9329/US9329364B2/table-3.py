"""Wide-angle lens, 5 elements, 1.5843 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.079  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0805, -0.0336, -0.0034, -0.0004, 0.0004, -0.0001),
    4: (-1.6041, 0.031, 0.0115, -0.0175, 0.0054, 0.0),
    6: (0.4296, -0.0459, -0.1499, 0.2669, -0.4039, 0.0),
    7: (0.0949, 0.0575, -0.0496, 0.0411, -0.0195, 0.0),
    8: (4.7668, -0.1412, -0.0187, -0.0195, 0.0255, 0.0),
    9: (-5.4498, -0.0376, 0.0032, 0.0012, -0.0008, 0.0),
    10: (-2.3801, 0.0028, -0.0038, 0.0026, -0.0004, 0.0),
    11: (-1.0871, -0.0032, -0.0004, 0.0012, 0.0005, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (9.4701, 0.9725, 1.716),  # 1
    (2.5495, 1.3516, None),
    (2.5297, 0.5, 1.534),
    (1.3237, 1.6038, None),
    (INF, 1.1727, None),  # 5
    (2.566, 1.3157, 1.534),
    (-1.2486, 0.4405, None),
    (-2.8821, 0.8, 1.642),
    (1.6882, 0.1378, None),
    (3.3504, 1.9619, 1.534),  # 10
    (-1.8518, 0.1, None),
    (INF, 0.7, 1.517),
    (INF, 1.201, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9329364B2/table-3")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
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
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
