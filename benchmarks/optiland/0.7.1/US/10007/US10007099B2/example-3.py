"""Zoom lens, 13 elements, 14.26 to 99.05 mm, f/3.6 to 5.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12

POSITIONS = {  # entrance pupil diameter, d5, d11, d17, d19, d24, d26
    1: (3.96111, 2.301, 26.501, 2.392, 3.53, 13.5, 1.116676),
    2: (7.516, 13.711, 8.831, 3.802, 8.133, 17.703, 1.16911),
    3: (18.0091, 30.225, 2.045, 14.447, 2.0, 13.5, 0.938915),
}

ASPHERES = {  # surface: K, A4, A6, A8
    13: (0.0, 1.6992e-05, 1.5202e-07, 1.0224e-08),
    14: (0.0, 9.3824e-05, 3.0875e-07, 1.2966e-08),
    18: (0.0, -0.0001094, -6.1173e-07, 0.0),
    19: (0.0, -0.00010586, -4.3117e-07, 0.0),
}  # fmt: skip


def rows(d5, d11, d17, d19, d24, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (55.637, 1.2, 1.8467),  # 1
        (35.997, 5.169, 1.497),
        (688.516, 0.1, None),
        (41.08, 4.006, 1.6968),
        (195.32, d5, None),  # 5
        (-454.535, 0.8, 1.9108),
        (10.583, 4.625, None),
        (-30.504, 0.8, 1.881),
        (29.951, 0.1, None),
        (22.006, 2.919, 1.9229),  # 10
        (-61.375, d11, None),
        (INF, 0.1, None),
        (15.66, 4.639, 1.7308),
        (-48.995, 2.624, None),
        (-48.941, 0.8, 1.9037),  # 15
        (12.525, 7.782, 1.497),
        (-12.999, d17, None),
        (-940.006, 4.2, 1.5831),
        (-36.781, d19, None),
        (-54.041, 0.8, 1.883),  # 20
        (22.058, 1.0, 1.497),
        (23.898, 1.948, None),
        (29.826, 2.894, 1.6541),
        (-131.437, d24, None),
        (INF, 4.2, 1.5168),  # 25
        (INF, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US10007099B2/example-3")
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
lens = build(table, epd=epd, angle=37.185)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
