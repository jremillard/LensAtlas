"""Camera lens, 2 elements, 3.498 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (65.85, -0.06152, -0.01515, -0.1136, 0.04456),
    3: (-0.09126, -0.01475, 0.006474, -0.003766, -0.00237),
    6: (0.07694, -0.02977, -0.006861, -0.0009187, 0.003984),
    7: (-0.4174, 0.01363, -0.0623, 0.03515, -0.005201),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.075, None),  # 1
    (-167.055, 1.4, 1.53),
    (-1.4769, 0.0, None),
    (INF, 0.05, None),
    (INF, 0.0, None),  # 5
    (3.3843, 0.78, 1.53),
    (1.7058, 0.8, None),
    (INF, 0.7, 1.493),
    (INF, 1.2658, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6833968B2/embodiment-4")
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
print(json.dumps(out))
