"""Fast two-group zoom lens for day and night cameras, 2.83-13.38 mm, f/1.36, embodiment 3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.14  # no value depends on it

POSITIONS = {  # d8, d17
    1: (34.37, 3.6),
    2: (3.64, 17.09),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (-1.22504, 8.3148e-05, 2.4138e-07, 1.089e-08, -3.0507e-10),
    10: (0.7079, 0.00031979, -1.7342e-06, 5.0208e-08, -1.0097e-09),
}  # fmt: skip


def rows(d8, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (24.57, 1.0, 1.7725),  # 1
        (9.5, 1.96, None),
        (12.76, 0.9, 1.78589),
        (7.73, 4.88, None),
        (-26.56, 0.9, 1.7725),  # 5
        (24.56, 0.36, None),
        (17.36, 2.59, 1.84665),
        (427.9, d8, None),
        (10.26, 3.76, 1.56872),
        (-30.07, 0.1, None),  # 10
        (18.31, 0.8, 1.80609),
        (6.57, 5.81, 1.56907),
        (-14.34, 0.1, None),
        (11.63, 0.8, 1.80609),
        (6.93, 2.0, None),  # 15
        (INF, 5.0, 1.5168),
        (INF, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6917477B2/embodiment-3")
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
print(json.dumps(out))
