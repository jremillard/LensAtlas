"""Camera lens, 3 elements, 3.656 mm, f/3. Optiland 0.7.1.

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
    1: (0.0, 0.03, -0.02, 0.036),
    2: (0.0, -0.026, 0.66, -2.0),
    5: (0.0, 0.014, -1.0, 2.65),
    6: (0.0, -0.1, -0.23, 0.23),
    7: (0.0, -0.28, -0.054, 0.033),
    8: (0.0, -0.15, 0.01, -0.003),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.34, 1.05, 1.525),  # 1
    (4.61, 0.06, None),
    (INF, 0.05, None),
    (INF, 0.21, None),
    (-1.35, 1.0, 1.525),  # 5
    (-1.54, 0.02, None),
    (2.95, 0.7994, 1.525),
    (2.17, 0.599, None),
    (INF, 0.5, 1.52),
    (INF, 0.5, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6985307B2/embodiment-1")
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
