"""Camera lens, 3 elements, 5.78 mm, f/2.89. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.29  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    4: (-5.133764, -0.085399701, 0.013753195, 0.001284789, 0.0007871367, -0.00027229081),
    5: (-1.0, 0.0025904634, -0.0022936834, 0.001672613, -1.5153239e-06, 5.8226132e-06),
    6: (15.93515, -0.022052877, 0.0057846857, -0.00067977882, -5.3894679e-06, 5.3941345e-08),
    7: (-8.00312, -0.017650433, 0.0017537839, -0.00011569205, 2.3483359e-06, 4.2411255e-09),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.0, None),  # 1
    (2.707, 1.05, 1.48749),
    (66.631, 1.229, None),
    (-2.141, 1.407, 1.50914),
    (-1.396, 0.1, None),  # 5
    (-26.318, 1.984, 1.58385),
    (2.883, 0.85, None),
    (INF, 0.5, 1.5168),
    (INF, 0.67, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7064905B2/embodiment-3")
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
