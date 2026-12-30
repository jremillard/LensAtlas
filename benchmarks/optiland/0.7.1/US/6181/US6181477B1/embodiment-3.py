"""Zoom lens, 2 elements, 2.5 mm, f/2.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.13  # no value depends on it

POSITIONS = {  # d7
    1: (0.73,),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.0852011, -0.033857, 0.0329758, -0.006429),
    2: (0.0, 0.200909, -0.169322, 0.445012, -0.150427),
    4: (0.0, -0.127562, 0.318856, -2.00083, 2.86738),
    5: (0.0, 0.0132522, 0.0373996, -0.0765258, 0.0576368),
}  # fmt: skip


def rows(d7):
    """Surfaces 1 to 7: radius, thickness, index."""
    return [
        (6.14, 0.7, 1.8061),  # 1
        (4.722, 0.33, None),
        (INF, 0.46, None),
        (-2.695, 1.08, 1.713),
        (-1.2, 0.62, None),  # 5
        (INF, 2.34, 1.5168),
        (INF, d7, None),  # 7
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US6181477B1/embodiment-3")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
    for i, (radius, thickness, index) in enumerate(table, start=1):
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
out["f_2"] = focal_length(build(table[3:5], first=4))
print(json.dumps(out))
