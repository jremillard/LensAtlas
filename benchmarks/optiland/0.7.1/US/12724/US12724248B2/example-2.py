"""Zoom lens, 20 elements, 72.1 to 194 mm, f/2.91 to 2.92. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13

POSITIONS = {  # entrance pupil diameter, d5, d7, d10, d12, d26, d30, d32, d38
    1: (24.7766, 2.0, 12.9395, 41.0706, 31.1131, 8.6126, 11.4375, 4.8173, 1.001608),
    2: (40.9722, 37.2532, 13.3049, 14.4825, 22.0825, 7.3749, 10.2207, 7.272, 1.001642),
    3: (66.4384, 74.449, 7.0327, 1.7781, 3.8635, 3.0, 18.8143, 3.0531, 1.001908),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    14: (0.0, -1.92978e-06, -1.13041e-09, -4.14285e-12, 2.70122e-15, 0.0, 0.0, 0.0, 0.0, 0.0),
    21: (0.0, -2.30167e-06, 1.60528e-08, -2.79593e-10, 3.56333e-12, -2.99479e-14, 1.59267e-16, -5.13117e-19, 9.08562e-22, -6.73031e-25),
    25: (4.96457, -7.33469e-06, 3.73637e-09, -2.02728e-11, 3.96198e-14, -3.21454e-17, 0.0, 0.0, 0.0, 0.0),
    26: (0.16956, 9.3356e-07, 3.87233e-11, -5.76068e-12, 1.59399e-14, -1.13648e-17, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d7, d10, d12, d26, d30, d32, d38):
    """Surfaces 1 to 38: radius, thickness, index."""
    return [
        (201.806, 2.0, 1.7859),  # 1
        (105.8912, 7.9804, 1.437),
        (-1011.6555, 0.15, None),
        (85.6799, 7.8992, 1.437),
        (1429.1643, d5, None),  # 5
        (76.2392, 1.5, 1.437),
        (39.5071, d7, None),
        (-106.8615, 1.1, 1.55032),
        (46.3999, 2.0369, 1.85883),
        (64.7231, d10, None),  # 10
        (47.2558, 2.4919, 1.8707),
        (79.3262, d12, None),
        (INF, 1.2, None),
        (56.7887, 2.3947, 1.8061),
        (69.4898, 0.15, None),  # 15
        (42.6395, 1.05, 1.8061),
        (27.2874, 7.2299, 1.437),
        (-2147.7312, 2.4306, None),
        (-96.8389, 2.0192, 1.80809),
        (-58.8663, 1.69, 1.6935),  # 20
        (68.4326, 1.0, None),
        (43.5305, 7.7797, 1.437),
        (-46.155, 1.05, 1.85451),
        (-1917.4093, 0.15, None),
        (66.4693, 6.3689, 1.7645),  # 25
        (-52.4075, d26, None),
        (-338.861, 1.9804, 1.86966),
        (-86.9582, 0.15, None),
        (1077.5821, 0.8, 1.755),
        (32.0123, d30, None),  # 30
        (58.1923, 5.789, 1.651),
        (-72.1469, d32, None),
        (-407.3581, 1.0, 1.437),
        (46.2549, 6.7685, None),
        (-31.6244, 1.0, 1.497),  # 35
        (-120.0951, 29.35, None),
        (INF, 2.5, 1.5168),
        (INF, d38, None),  # 38
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US12724248B2/example-2")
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
lens = build(table, epd=epd, angle=16.44)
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
