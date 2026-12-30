"""Camera lens, 3 elements, 3.697 mm, f/3.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.023, -0.015, 0.033),
    2: (0.0, -0.024, 0.72, -2.1),
    5: (0.0, 0.033, -0.83, 1.9),
    6: (0.0, -0.16, -0.11, 0.16),
    7: (0.0, -0.31, -0.00042, 0.0089),
    8: (0.0, -0.148, 0.0121, -0.0028),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.36, 1.07, 1.525),  # 1
    (4.68, 0.06, None),
    (INF, 0.05, None),
    (INF, 0.21, None),
    (-1.37, 0.95, 1.525),  # 5
    (-1.56, 0.02, None),
    (3.0, 0.81, 1.525),
    (2.2, 0.6238, None),
    (INF, 0.5, 1.52),
    (INF, 0.5, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6985307B2/embodiment-2")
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
out["f_L1"] = None  # this program cannot calculate it
out["f_L2"] = None  # this program cannot calculate it
out["f_L3"] = None  # this program cannot calculate it
print(json.dumps(out))
