"""Zoom lens, 11 elements, 16.45 to 48.5 mm, f/3.67 to 6.52. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9

POSITIONS = {  # entrance pupil diameter, d5, d16, d18, d20
    1: (4.48229, 23.92, 5.33, 3.62, 10.05493),
    2: (6.45756, 6.72, 10.92, 11.16, 10.059784),
    3: (7.43865, 2.05, 14.92, 15.15, 10.056372),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.0, 3.36194e-05, 6.64302e-08, -5.94762e-10, 7.09446e-13),
    6: (0.0, -1.51373e-05, -1.50803e-07, 2.94929e-09, -4.7816e-11),
    13: (0.0, -8.76066e-05, 2.15101e-07, -3.75172e-08, 1.39218e-09),
    17: (0.0, 4.14606e-05, 2.35903e-07, -2.11292e-08, 3.33497e-10),
    18: (0.0, 7.60623e-05, -2.20545e-07, -8.35741e-09, 1.26712e-10),
}  # fmt: skip


def rows(d5, d16, d18, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (318.194, 1.2, 1.83481),  # 1
        (13.3339, 0.1146, 1.56093),
        (11.8585, 4.98, None),
        (20.3293, 2.5326, 1.92286),
        (36.1595, d5, None),  # 5
        (16.0234, 1.0, 1.83441),
        (11.8242, 3.3, 1.755),
        (46.9472, 1.5, None),
        (INF, 2.1, None),
        (10.4476, 0.7, 1.953747),  # 10
        (7.2259, 4.0, 1.496997),
        (-29.7417, 1.4, None),
        (15.1738, 0.8, 1.801387),
        (10.8696, 0.6, None),
        (151.5835, 0.8, 1.788),  # 15
        (48.2029, d16, None),
        (-21.9436, 1.0, 1.801387),
        (250.0319, d18, None),
        (-412.1948, 4.5, 1.953747),
        (-31.6185, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US11966032B2/example-7")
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
lens = build(table, epd=epd, angle=43.04)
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
