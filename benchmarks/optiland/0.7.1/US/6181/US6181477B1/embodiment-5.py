"""Zoom lens, 2 elements, 2.8 mm, f/2.83. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.14  # no value depends on it

POSITIONS = {  # d7
    1: (0.72,),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.066977, -0.0430707, 0.0751205, -0.040747),
    2: (0.0, 0.141687, -0.210835, 0.529713, -0.750323),
    4: (0.0, -0.246256, 0.927029, -6.41748, 10.7157),
    5: (0.0, 0.0298176, -0.0602561, 0.37781, -0.494721),
}  # fmt: skip


def rows(d7):
    """Surfaces 1 to 7: radius, thickness, index."""
    return [
        (4.014, 0.7, 1.8061),  # 1
        (6.875, 0.26, None),
        (INF, 0.18, None),
        (-1.644, 1.07, 1.58913),
        (-1.05, 0.63, None),  # 5
        (INF, 2.34, 1.5168),
        (INF, d7, None),  # 7
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US6181477B1/embodiment-5")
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
