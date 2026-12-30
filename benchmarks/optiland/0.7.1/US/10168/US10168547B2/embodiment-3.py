"""Zoom lens, 28 elements, 103.02 to 339.518 mm, f/4.12 to 6.49. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 19

POSITIONS = {  # entrance pupil diameter, d6, d19, d27, d37, d39, d43, d45
    1: (25.0, 1.0, 16.5852, 4.781, 11.2758, 26.22, 11.7, 1.022696),
    2: (36.2184, 32.0, 9.0733, 5.7197, 8.8595, 17.1291, 29.7804, 0.973977),
    3: (52.3077, 61.9484, 1.8, 2.6664, 1.9998, 15.0002, 49.0957, 0.969071),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    38: (0.0, 5.5304e-05, -8.74771e-07, 8.91726e-09, -4.7104e-11),
    39: (0.0, 6.02177e-05, -8.7679e-07, 9.24437e-09, -5.55747e-11),
}  # fmt: skip


def rows(d6, d19, d27, d37, d39, d43, d45):
    """Surfaces 1 to 45: radius, thickness, index."""
    return [
        (111.5219, 2.2, 1.8061),  # 1
        (61.0274, 0.01, 1.56732),
        (61.0274, 5.1496, 1.59282),
        (172.2703, 0.2, None),
        (97.1005, 5.169, 1.497),  # 5
        (-935.1938, d6, None),
        (45.3396, 4.843, 1.80518),
        (-159.137, 0.01, 1.56732),
        (-159.137, 0.8, 1.62004),
        (54.0098, 15.1913, None),  # 10
        (-692.5256, 0.8, 1.84666),
        (26.1264, 0.01, 1.56732),
        (26.1264, 2.1451, 1.58144),
        (64.7698, 2.3176, None),
        (-50.9071, 1.3138, 1.80518),  # 15
        (-35.2186, 0.2, None),
        (-40.4345, 0.8, 1.7433),
        (110.8426, 1.5755, None),
        (INF, d19, None),
        (41.851, 3.9858, 1.497),  # 20
        (-56.27, 0.2, None),
        (154.9743, 1.6804, 1.497),
        (-179.9708, 0.2, None),
        (115.3527, 3.7261, 1.54814),
        (-31.5119, 0.01, 1.56732),  # 25
        (-31.5119, 0.8, 1.90366),
        (-100.0427, d27, None),
        (-32.265, 0.8, 1.83481),
        (28.8492, 0.01, 1.56732),
        (28.8492, 3.887, 1.69895),  # 30
        (-73.1779, 11.4428, None),
        (518.4064, 4.0386, 1.51742),
        (-26.6781, 0.2, None),
        (50.7266, 4.4487, 1.51823),
        (-26.7657, 0.01, 1.56732),  # 35
        (-26.7657, 0.8, 1.90366),
        (-79.4442, d37, None),
        (89.2027, 0.8, 1.4971),
        (20.9138, d39, None),
        (-85.0173, 0.8, 1.8042),  # 40
        (22.2781, 0.01, 1.56732),
        (22.2781, 2.6562, 1.84666),
        (145.8321, d43, None),
        (INF, 4.2, 1.5168),
        (INF, d45, None),  # 45
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US10168547B2/embodiment-3")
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
lens = build(table, epd=epd, angle=5.8936)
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
