"""Zoom lens, 11 elements, 5 to 24 mm, f/3.6 to 5.02. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15

POSITIONS = {  # entrance pupil diameter, d8, d14, d17, d25
    1: (1.38889, 0.8, 10.06, 10.26, 8.75),
    2: (4.78088, 10.18, 0.68, 3.366, 15.651),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    7: (0.0, -4.1e-05, 1.88e-07, -1.5e-08, 1.38e-10, 0.0),
    8: (0.0, -2e-05, 2.72e-07, -1.2e-08, 1.37e-10, 0.0),
    9: (0.0, 0.001078, -8.4e-05, 5.37e-06, -1.8e-07, 2.23e-09),
    10: (0.0, 0.000601, -3.9e-05, -3.6e-06, 7.21e-07, -3.1e-08),
    16: (0.0, -0.00055, 8.99e-07, -7.1e-07, -2e-07, 0.0),
    17: (0.0, -0.0004, -3.9e-06, -2.8e-07, -2e-07, 0.0),
    24: (0.0, -0.00019, 2.5e-05, -2.3e-06, 3.81e-08, 0.0),
    25: (0.0, 0.000522, 3.14e-05, -1.9e-06, 1.77e-08, 0.0),
}  # fmt: skip


def rows(d8, d14, d17, d25):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (186.0803, 0.75, 1.9037),  # 1
        (12.199, 2.0, None),
        (INF, 9.1, 1.8467),
        (INF, 0.28, None),
        (-120.958, 1.51, 1.6516),  # 5
        (-20.0431, 0.1, None),
        (14.385, 2.55, 1.5533),
        (-26.59, d8, None),
        (-12.831, 0.8, 1.544),
        (8.074, 1.127, None),  # 10
        (-19.6712, 1.68, 1.8467),
        (-5.006, 0.0, None),
        (-5.006, 0.65, 1.8823),
        (-132.871, d14, None),
        (INF, 0.1, None),  # 15
        (11.953, 1.07, 1.4981),
        (-150.0, d17, None),
        (9.878, 2.0, 1.497),
        (-47.17, 0.397, None),
        (11.224, 2.0, 1.497),  # 20
        (-32.236, 0.0, None),
        (-32.236, 2.0, 1.8061),
        (7.522, 0.1, None),
        (7.533, 2.0, 1.544),
        (32.1223, d25, None),  # 25
        (INF, 0.3, 1.5163),
        (INF, 0.4, None),
        (INF, 0.5, 1.5163),
        (INF, 0.8, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US9645368B2/table-1")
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
lens = build(table, epd=epd, angle=40.2245)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
lens = build(table, epd=epd, angle=9.38343)
out["ih_2"] = chief_ray_height(lens)
print(json.dumps(out))
