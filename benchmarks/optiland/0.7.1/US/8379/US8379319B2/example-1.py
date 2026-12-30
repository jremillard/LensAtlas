"""Zoom lens, 10 elements, 5.55 to 52.43 mm, f/3.58 to 5.98. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13

POSITIONS = {  # entrance pupil diameter, d5, d11, d17, d19, d23
    1: (1.55028, 0.9, 10.45, 4.1328, 3.549, 0.420046),
    2: (5.53579, 15.898, 1.5465, 5.9161, 8.9022, 0.413818),
    3: (8.76756, 20.3998, 0.7501, 15.3703, 3.3954, 0.384519),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 0.00025493, -3.024e-06, 0.0, 0.0),
    7: (-0.2571, 0.00062078, 3.0331e-05, 6.4692e-08, 7.4486e-08),
    13: (-0.8618, -0.00032437, -1.4481e-06, 0.0, 0.0),
    14: (0.0, 0.00013969, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d11, d17, d19, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (52.8697, 0.9, 1.92286),  # 1
        (32.529, 2.9, 1.49782),
        (-188.7111, 0.1, None),
        (21.4921, 2.45, 1.729157),
        (55.4898, d5, None),  # 5
        (62.3072, 0.9, 1.85135),
        (5.2329, 2.55, None),
        (-20.6162, 0.6, 1.816),
        (15.8728, 0.4, None),
        (10.5118, 1.25, 1.94595),  # 10
        (54.1423, d11, None),
        (INF, 0.45, None),
        (6.0329, 2.2, 1.59252),
        (-11.9281, 0.6, None),
        (6.108, 1.7, 1.696797),  # 15
        (-19.41, 0.4, 1.90366),
        (3.8342, d17, None),
        (9.8693, 2.7, 1.48749),
        (-45.6869, d19, None),
        (INF, 0.21, 1.51633),  # 20
        (INF, 0.39, None),
        (INF, 0.5, 1.51633),
        (INF, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US8379319B2/example-1")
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
# From surface 19, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[18:-1])
lens = build(table, epd=epd, angle=37.72)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
# From surface 19, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[18:-1])
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
# From surface 19, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[18:-1])
print(json.dumps(out))
