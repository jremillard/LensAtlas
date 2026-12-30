"""Camera lens, 12 elements, 74.98 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    15: (0.0, -3.75e-06, 3.704e-10, -5.545e-13),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.0, None),  # 1
    (-755.31, 7.8, 1.51635),
    (74.452, 11.0, None),
    (-446.68, 4.5, 1.51682),
    (68.786, 15.1, 1.62017),  # 5
    (-403.88, 5.76, None),
    (103.66, 14.0, 1.43876),
    (-233.75, 5.41, None),
    (67.803, 12.9, 1.49702),
    (453.16, 16.753, None),  # 10
    (70.795, 11.85, 1.71705),
    (-202.42, 11.5, 1.65416),
    (81.752, 6.413, None),
    (INF, 2.67, None),
    (-260.53296, 3.6, 1.71743),  # 15
    (37.047, 8.9, None),
    (-35.227, 3.6, 1.61664),
    (52.708, 10.2, 1.78805),
    (-53.088, 0.2, None),
    (-202.42, 5.7, 1.81605),  # 20
    (-63.096, 0.2, None),
    (50.119, 7.0, 1.49702),
    (1295.7, 36.153, None),
    (INF, -0.003673, None),  # 24
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7446944B2/lens-table-3")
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
