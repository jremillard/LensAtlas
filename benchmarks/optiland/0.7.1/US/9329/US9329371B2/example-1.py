"""Zoom lens, 10 elements, 4.4 to 17.65 mm, f/1.86 to 2.67. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10

POSITIONS = {  # entrance pupil diameter, d3, d9, d17, d19, d23
    1: (2.3688, 0.49969, 15.82231, 4.93279, 3.10867, 0.600143),
    2: (3.15905, 2.79101, 9.93917, 5.6973, 4.73594, 0.600204),
    3: (4.50003, 7.12071, 5.34659, 6.79084, 7.15807, 0.600245),
    4: (6.59899, 12.63808, 2.30028, 9.32525, 9.44467, 0.600296),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -0.00016736, -2.6945e-06, -4.1724e-09, -6.2474e-09),
    11: (0.0, -0.00013776, 5.029e-07, 0.0, 0.0),
    12: (0.0, 8.3651e-05, 1.5684e-06, 0.0, 0.0),
    18: (0.0, -0.00014846, 1.0242e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d9, d17, d19, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (31.1714, 0.8, 1.92286),  # 1
        (19.9477, 3.7, 1.882997),
        (204.6283, d3, None),
        (79.4369, 0.8, 1.8061),
        (5.7047, 4.3, None),  # 5
        (-11.4129, 0.5, 1.804),
        (167.343, 0.39, None),
        (31.8588, 1.5, 1.945944),
        (-40.3748, d9, None),
        (INF, 0.3, None),  # 10
        (8.4088, 2.6, 1.6935),
        (-46.9548, 0.2, None),
        (9.3404, 2.55, 1.49782),
        (-32.0335, 0.5, 1.90366),
        (6.3494, 1.1, None),  # 15
        (11.2931, 1.95, 1.49782),
        (-19.0477, d17, None),
        (9.9161, 1.8, 1.592014),
        (24.0902, d19, None),
        (INF, 0.21, 1.51633),  # 20
        (INF, 0.6, None),
        (INF, 0.5, 1.51633),
        (INF, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US9329371B2/example-1")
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
lens = build(table, epd=epd, angle=44.5504)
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
epd, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
print(json.dumps(out))
