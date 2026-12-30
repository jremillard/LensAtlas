"""Zoom lens, 12 elements, 1 to 28.155 mm, f/2.88 to 4.37. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d14, d16, d19, d21, d23
    1: (0.152, 12.502, 0.325, 3.154, 0.523, 2.213, 0.122196),
    2: (5.806, 3.564, 1.801, 1.679, 1.076, 3.14, 0.121732),
    3: (9.926, 1.156, 2.907, 0.572, 1.822, 3.494, 0.122745),
    4: (11.464, 0.595, 3.276, 0.203, 3.814, 1.884, 0.121692),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, -0.00264044, -0.000324761, 6.93382e-05, -1.80907e-05),
    12: (0.629828, -0.00637542, 0.000533983, -0.000718124, 0.000271215),
    15: (0.0, 0.0419647, -0.0198669, 0.0, 0.0),
    16: (0.0, 0.0347302, -0.0181321, -0.00177656, 0.0),
    20: (1.978378, -0.0116973, -0.000720726, -8.01913e-05, -0.000112751),
    21: (0.0, 0.00245277, 0.000209185, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d10, d14, d16, d19, d21, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (17.4618, 0.284, 1.90366),  # 1
        (10.0633, 0.916, 1.497),
        (-84.046, 0.041, None),
        (9.108, 0.616, 1.603),
        (26.3382, d5, None),  # 5
        (34.0586, 0.142, 1.883),
        (2.7698, 1.06, None),
        (-7.0207, 0.122, 1.72),
        (5.328, 0.441, 1.94595),
        (22.4923, d10, None),  # 10
        (INF, 0.223, None),
        (4.0624, 0.52, 1.6968),
        (-3.3355, 0.122, 1.68893),
        (-6.4994, d14, None),
        (-4.2521, 0.122, 1.55332),  # 15
        (114.3704, d16, None),
        (4.2638, 0.55, 1.603),
        (-2.0317, 0.102, 1.72047),
        (3.3746, d19, None),
        (3.4342, 0.594, 1.618),  # 20
        (-4.9943, d21, None),
        (INF, 0.189, 1.5168),
        (INF, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7848028B2/embodiment-3")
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
print(json.dumps(out))
