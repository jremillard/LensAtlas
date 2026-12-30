"""Zoom lens, 9 elements, 7.004 to 32.883 mm, f/3.65 to 5.96. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.35  # no value depends on it

POSITIONS = {  # d3, d9, d16, d18, d22
    1: (1.2, 18.18384, 5.19542, 2.63847, 0.616752),
    2: (6.65747, 8.93704, 6.88247, 4.13847, 0.599671),
    3: (11.12631, 2.0, 15.66922, 3.13847, 0.582468),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (-2.6659, 0.0011146, -7.407e-06, 2.7937e-07, -8.4053e-10),
    11: (-0.5839, -0.00022162, 1.0768e-05, -2.1004e-06, 1.3916e-07),
    17: (3.9697, -0.00049378, -1.5046e-05, 5.7309e-07, -5.2259e-08),
}  # fmt: skip


def rows(d3, d9, d16, d18, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (18.7774, 0.9, 1.92286),  # 1
        (14.8285, 3.5, 1.64),
        (327.5331, d3, None),
        (207.8041, 1.0, 1.8061),
        (6.6834, 2.8, None),  # 5
        (-23.8292, 0.7, 1.754998),
        (30.7044, 0.2, None),
        (13.8862, 1.8, 1.808095),
        (-571.0644, d9, None),
        (INF, 1.5, None),  # 10
        (9.4106, 1.7, 1.58913),
        (-17.536, 0.2, None),
        (6.5909, 2.7, 1.49782),
        (33.7951, 1.2, 1.795041),
        (4.639, 1.0, None),  # 15
        (INF, d16, None),
        (10.8254, 1.7, 1.51633),
        (77.6555, d18, None),
        (INF, 0.553, 1.54437),
        (INF, 0.513, None),  # 20
        (INF, 0.5, 1.51633),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8390937B2/example-4")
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
