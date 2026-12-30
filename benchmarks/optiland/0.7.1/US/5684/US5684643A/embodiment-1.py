"""Camera lens, 8 elements, 4.12 mm, f/0.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (0.0, -3.913e-05, -4.109e-07, 4.183e-09, -3.552e-11),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (37.102, 1.3, 1.7432),  # 1
    (12.987, 5.5, None),
    (-142.5, 1.2, 1.6968),
    (21.312, 3.89, None),
    (76.198, 4.18, 1.84666),  # 5
    (-21.584, 3.45, None),
    (12.734, 2.5, 1.84666),
    (6.818, 6.66, None),
    (INF, 9.11, None),
    (-106.721, 4.03, 1.788),  # 10
    (-17.223, 0.1, None),
    (49.138, 1.2, 1.84666),
    (10.144, 8.12, 1.7725),
    (-74.2, 0.11, None),
    (13.765, 5.7, 1.66625),  # 15
    (-51.786, 3.7, None),
    (INF, 5.7, 1.49782),
    (INF, 0.0003502165, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5684643A/embodiment-1")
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
