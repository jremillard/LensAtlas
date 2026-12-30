"""Zoom lens, 8 elements, 10.25 to 29.3 mm, f/3.45 to 6.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.51  # no value depends on it

POSITIONS = {  # d6, d15, d17
    1: (21.29573, 14.64685, 0.50004),
    2: (8.5808, 22.09392, 0.500127),
    3: (1.00965, 34.76978, 0.500363),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.6143, 1.0757e-05, 6.9971e-07, -8.7059e-09, 5.4631e-11),
    15: (-3.7879, 0.00013194, 8.9518e-07, 1.9802e-07, -7.9333e-09),
}  # fmt: skip


def rows(d6, d15, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (46.1233, 1.0, 1.8061),  # 1
        (8.7561, 5.5, None),
        (82.6489, 1.0, 1.6968),
        (24.5803, 2.7127, None),
        (21.5657, 2.2, 1.84666),  # 5
        (67.1646, d6, None),
        (16.5245, 1.55, 1.816),
        (-1644.54, 1.0, None),
        (INF, 1.0, None),
        (13.4354, 2.0, 1.497),  # 10
        (-32.6173, 5.0, 2.0033),
        (-11300.0, 1.0, None),
        (405.87, 1.0, 1.883),
        (7.7525, 3.8, 1.497),
        (-26.2988, d15, None),  # 15
        (INF, 3.07, 1.5168),
        (INF, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8477427B2/example-5")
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
