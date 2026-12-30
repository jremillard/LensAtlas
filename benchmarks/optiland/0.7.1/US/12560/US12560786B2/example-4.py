"""Zoom projection lens, 25 elements, -5.434 to --5.434 to -5.8289 mm, f/-1.99436 to -1.99526, f/-1.99 to -2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 39
DISTANCE = 1080.0  # of the object

POSITIONS = {  # entrance pupil diameter, d30, d36, d45, d51, d53
    1: (2.72468, 103.3546, 2.0, 2.9795, 16.4082, 1.71631),
    2: (2.81364, 97.7428, 7.6118, 2.578, 16.8098, 1.724968),
    3: (2.92137, 90.8705, 14.4841, 2.0106, 17.3772, 1.735591),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    7: (0.0, 2.65545e-06, -8.20476e-08, 1.02989e-10, -2.05854e-13, 1.64815e-16),
    8: (-0.818557, -7.36148e-06, -1.13323e-07, -1.79012e-10, 5.00901e-13, 7.89965e-16),
    17: (0.0, -9.22575e-07, 1.46881e-08, -2.16849e-10, 8.13184e-13, -8.0014e-16),
    18: (0.0, 9.92281e-06, 1.18818e-08, 7.6135e-11, -3.73431e-13, 9.91327e-16),
}  # fmt: skip


def rows(d30, d36, d45, d51, d53):
    """Surfaces 1 to 53: radius, thickness, index."""
    return [
        (87.8199, 4.5, 1.84666),  # 1
        (46.7862, 11.9517, None),
        (74.8729, 8.7433, 1.85883),
        (149.5599, 2.1504, None),
        (48.3711, 2.5, 1.87071),  # 5
        (23.172, 4.5389, None),
        (24.0001, 2.6, 1.5856),
        (12.3863, 13.2625, None),
        (77.8196, 3.4618, 1.5168),
        (-262.7054, 5.9515, None),  # 10
        (-393.7952, 3.1011, 1.61997),
        (-43.755, 0.9016, None),
        (153.2158, 7.8266, 1.437),
        (-22.5555, 1.9121, None),
        (-26.4878, 1.5, 1.86966),  # 15
        (468.499, 4.1137, None),
        (-44.1956, 6.9998, 1.80755),
        (-21.5659, 2.1989, None),
        (812.2899, 13.2888, 1.497),
        (-42.8369, 7.8004, None),  # 20
        (101.6306, 7.9733, 1.92286),
        (-3400.5577, 0.2, None),
        (38.5521, 14.3644, 1.92286),
        (87.2562, 14.8306, None),
        (-206.7626, 5.0, 1.80809),  # 25
        (40.2391, 9.8526, None),
        (-43.3497, 10.0, 1.77047),
        (145.5038, 20.6353, None),
        (-131.4023, 12.2656, 1.85451),
        (-44.9982, d30, None),  # 30
        (190.4978, 6.1769, 1.7725),
        (-190.4978, 46.413, None),
        (-58.5159, 1.5, 1.5927),
        (58.5159, 2.9182, None),
        (67.3696, 8.0228, 1.497),  # 35
        (-48.2986, d36, None),
        (30.103, 6.0971, 1.673),
        (74.8463, 1.9444, None),
        (INF, 0.2, None),
        (38.3986, 1.5, 1.5168),  # 40
        (19.4683, 28.1509, None),
        (-25.7581, 1.5, 1.738),
        (-371.8677, 1.088, None),
        (212.7718, 7.8666, 1.437),
        (-30.3853, d45, None),  # 45
        (69.0699, 7.726, 1.497),
        (-69.0699, 1.0111, None),
        (63.9146, 1.8, 1.738),
        (32.048, 3.2634, None),
        (38.1248, 10.054, 1.437),  # 50
        (-73.76, d51, None),
        (INF, 31.9, 1.5168),
        (INF, d53, None),  # 53
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US12560786B2/example-4")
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
lens = build(table, epd=epd, distance=DISTANCE)
out["bf_1"] = focus(lens)
lens = build(table, epd=epd, angle=67.2198)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
lens = build(table, epd=epd, distance=DISTANCE)
out["bf_2"] = focus(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
lens = build(table, epd=epd, distance=DISTANCE)
out["bf_3"] = focus(lens)
print(json.dumps(out))
