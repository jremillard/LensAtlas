"""Zoom lens, 11 elements, 4.63 to 61.5 mm, f/3.47 to 6.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12

POSITIONS = {  # entrance pupil diameter, d5, d11, d18, d22, d26
    1: (1.33429, 0.9356, 13.2196, 5.8446, 3.6761, 0.400178),
    2: (4.77099, 15.1545, 2.0216, 5.4441, 12.8974, 0.39981),
    3: (10.082, 21.806, 0.75, 20.5198, 2.5, 0.400043),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (-0.379, -0.000352091, -6.99485e-06, 0.0, 0.0),
    19: (0.0, 2.24029e-05, 2.12428e-06, -7.86881e-08, 1.91369e-09),
}  # fmt: skip


def rows(d5, d11, d18, d22, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (56.6215, 1.0246, 1.92286),  # 1
        (33.4397, 1.7903, 1.49782),
        (-103.5169, 0.1, None),
        (21.0388, 1.9979, 1.72916),
        (48.7444, d5, None),  # 5
        (-70.788, 0.7186, 1.883),
        (5.6866, 1.9, None),
        (-19.902, 0.6, 1.883),
        (15.1586, 0.4, None),
        (11.4098, 1.3583, 1.94595),  # 10
        (-490.2556, d11, None),
        (INF, 0.45, None),
        (5.0795, 1.5309, 1.6779),
        (-204.9622, 0.7748, None),
        (9.6996, 0.6, 2.00069),  # 15
        (4.3732, 0.4373, None),
        (10.7905, 1.8182, 1.49782),
        (-28.9052, d18, None),
        (16.9034, 1.7715, 1.77377),
        (-32.1228, 0.2518, None),  # 20
        (-26.8909, 0.6, 1.84666),
        (182.544, d22, None),
        (INF, 0.21, 1.51633),
        (INF, 0.39, None),
        (INF, 0.5, 1.51633),  # 25
        (INF, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US8995064B2/example-2")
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
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
epd, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
lens = build(table, epd=epd, angle=42.3)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
