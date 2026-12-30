"""Zoom lens, 12 elements, 6.81 to 12.12 mm, f/4 to 5.82. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12

POSITIONS = {  # entrance pupil diameter, d9, d21
    1: (1.7025, 17.61, 13.935303),
    2: (2.02838, 8.39, 17.533157),
    3: (2.08247, 2.5, 21.62364),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-2.6202, 0.00017795, -8.50902e-07, 8.80151e-09, -4.92063e-11),
    4: (-9.6801, 0.000334768, -2.3145e-06, 2.38667e-08, -6.6272e-11),
    21: (-10.9668, 5.14793e-05, -1.99076e-07, 1.90083e-08, -3.13156e-10),
}  # fmt: skip


def rows(d9, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (25.4963, 1.6, 1.693501),  # 1
        (8.7016, 8.3378, None),
        (1761.2505, 1.0, 1.77377),
        (16.2941, 3.8243, None),
        (320.1643, 1.0, 1.49782),  # 5
        (15.1875, 2.5797, 1.834),
        (65.6207, 1.285, None),
        (17.596, 1.0216, 1.75692),
        (22.0706, d9, None),
        (34.9822, 3.0305, 1.58144),  # 10
        (-131.0907, 4.21, None),
        (INF, 0.1, None),
        (10.5784, 2.0, 1.49782),
        (-25.3658, 0.8, 1.744),
        (24.7717, 1.795, None),  # 15
        (15.4535, 0.8, 1.719995),
        (8.7427, 6.6128, 1.49782),
        (-79.6252, 1.5, None),
        (31.6386, 4.0, 1.49782),
        (-8.8693, 1.0, 1.77377),  # 20
        (-31.4776, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US9134516B2/example-5")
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
lens = build(table, epd=epd, angle=50.875)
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
