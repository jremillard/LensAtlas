"""Zoom lens, 7 elements, 28.67 to 78.86 mm, f/4.6 to 12.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d13
    1: (9.5127, 8.31243),
    2: (4.2, 26.89056),
    3: (0.9, 58.62645),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -0.00024953, -4.3594e-06, -1.0576e-09),
    9: (-2.1815, 0.00013309, 1.6863e-06, 1.0558e-08),
}  # fmt: skip


def rows(d8, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (-37.6299, 1.2, 1.79952),  # 1
        (1394.2381, 0.2, None),
        (22.9698, 1.5, 1.52542),
        (22.4541, 3.4401, None),
        (28.6292, 1.2, 1.72342),  # 5
        (11.0958, 3.1401, 1.58913),
        (-11.0958, 0.95, None),
        (INF, d8, None),
        (-28.5717, 0.3, 1.5254),
        (-39.3868, 2.0847, 1.57501),  # 10
        (-17.5385, 3.5974, None),
        (-7.9193, 1.3, 1.72916),
        (-29.8254, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6333824B1/embodiment-8")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
