"""Zoom lens, 26 elements, 103.006 to 388.015 mm, f/4.12 to 6.49. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 19

POSITIONS = {  # entrance pupil diameter, d6, d19, d35, d37, d41, d43
    1: (24.999, 1.0, 18.8597, 13.4231, 27.6086, 11.7, 1.070227),
    2: (38.6643, 41.1, 12.4399, 9.3753, 20.6617, 29.1146, 0.946597),
    3: (59.7817, 66.9974, 1.8, 2.0, 15.9138, 51.8778, 1.091415),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    36: (0.0, 4.50634e-05, -5.17727e-07, 2.7571e-09, -7.82291e-12),
    37: (0.0, 4.71906e-05, -4.64808e-07, 1.74656e-09, -4.65745e-12),
}  # fmt: skip


def rows(d6, d19, d35, d37, d41, d43):
    """Surfaces 1 to 43: radius, thickness, index."""
    return [
        (109.1237, 2.2, 1.8061),  # 1
        (67.4482, 0.5, None),
        (67.1064, 6.8521, 1.497),
        (293.8739, 0.2, None),
        (140.7575, 5.3117, 1.497),  # 5
        (-525.2309, d6, None),
        (45.8345, 5.3048, 1.80518),
        (-286.9494, 0.01, 1.56732),
        (-286.9494, 0.8, 1.62004),
        (42.4779, 17.5285, None),  # 10
        (-250.4296, 0.8, 1.84666),
        (37.6982, 0.01, 1.56732),
        (37.6982, 2.4805, 1.56732),
        (137.2689, 9.3079, None),
        (-42.056, 1.5008, 1.80518),  # 15
        (-30.1339, 0.2, None),
        (-32.2581, 0.8, 1.56883),
        (90.517, 1.7059, None),
        (INF, d19, None),
        (38.0993, 4.7877, 1.497),  # 20
        (-53.1827, 0.4, None),
        (53.7872, 5.0301, 1.54814),
        (-30.8942, 0.01, 1.56732),
        (-30.8942, 0.8, 1.90366),
        (-738.2469, 2.3981, None),  # 25
        (-63.6524, 0.8, 1.83481),
        (22.2633, 0.01, 1.56732),
        (22.2633, 4.9937, 1.69895),
        (-128.8421, 16.6142, None),
        (120.6959, 4.3665, 1.51742),  # 30
        (-30.6254, 0.2, None),
        (38.9402, 4.9457, 1.51823),
        (-32.8577, 0.01, 1.56732),
        (-32.8577, 0.8, 1.90366),
        (-865.4862, d35, None),  # 35
        (88.833, 0.8, 1.4971),
        (20.4488, d37, None),
        (-84.8482, 0.8, 1.8042),
        (25.9637, 0.01, 1.56732),
        (25.9637, 2.9204, 1.84666),  # 40
        (245.5018, d41, None),
        (INF, 4.2, 1.5168),
        (INF, d43, None),  # 43
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US10168547B2/embodiment-2")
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
lens = build(table, epd=epd, angle=5.9002)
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
