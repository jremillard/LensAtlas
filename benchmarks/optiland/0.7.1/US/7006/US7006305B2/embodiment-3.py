"""Camera lens, 3 elements, 4.5 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    1: (0.3524, 0.00038084, 0.0005327),
    2: (2.9258, 0.0056408, 0.0),
    4: (0.82622, -0.097733, 0.014302),
    5: (-0.72104, 0.037885, -0.020112),
    6: (576.89, 0.0034088, 0.0),
    7: (-16.741, -0.024078, 0.0013122),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.04, 1.06, 1.5256),  # 1
    (5.6, 0.46, None),
    (INF, 0.66, None),
    (-1.36, 1.22, 1.5256),
    (-0.97, 0.1, None),  # 5
    (-58.12, 1.45, 1.5839),
    (2.94, 0.14, None),
    (INF, 1.51, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7006305B2/embodiment-3")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
