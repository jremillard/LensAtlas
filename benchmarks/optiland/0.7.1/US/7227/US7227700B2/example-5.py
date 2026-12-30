"""Zoom lens, 8 elements, 4.82 to 13.8 mm, f/2.02 to 3.56. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7

POSITIONS = {  # entrance pupil diameter, from F/10, not given, d6, d14, d20
    1: (0.482, 16.37216, 5.18651, 0.590137),
    2: (0.819999, 7.57905, 10.40532, 0.590225),
    3: (1.37999, 2.49065, 19.05186, 0.590434),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.4271, -5.2411e-05, -3.0846e-06, 2.0365e-07, -4.9556e-09),
    8: (-0.858, -1.7675e-06, 2.4805e-07, -1.5847e-08, -1.85e-09),
    9: (-1.8063, 0.0, 0.0, -8.1833e-08, 0.0),
}  # fmt: skip


def rows(d6, d14, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (18.1823, 1.7, 1.75039),  # 1
        (4.9852, 4.0, None),
        (-12.7107, 1.1, 1.497),
        (22.0104, 0.8, None),
        (18.1723, 2.0, 1.85026),  # 5
        (-81.0308, d6, None),
        (INF, 0.4, None),
        (7.9332, 2.8, 1.58332),
        (-36.7576, 0.5, None),
        (11.2765, 3.2, 1.65844),  # 10
        (-12.1518, 1.0, 1.85026),
        (5.5478, 1.0, None),
        (11.429, 2.0, 1.497),
        (-18.6754, d14, None),
        (12.0, 2.1, 1.48749),  # 15
        (-161.0078, 1.1838, None),
        (INF, 1.56, 1.5168),
        (INF, 0.6736, None),
        (INF, 0.5, 1.5168),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US7227700B2/example-5")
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
lens = build(table, epd=epd, angle=39.42)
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
