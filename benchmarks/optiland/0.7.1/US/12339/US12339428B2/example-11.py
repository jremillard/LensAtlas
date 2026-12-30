"""Zoom lens, 19 elements, 24.726 to 85.004 mm, f/3.65 to 4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14

POSITIONS = {  # entrance pupil diameter, d5, d13, d21, d27, d30, d34
    1: (6.77349, 1.5, 13.72037, 8.9515, 1.97894, 10.03133, 11.706871),
    2: (12.5013, 24.03902, 5.30562, 2.76337, 1.51459, 16.6838, 19.349193),
    3: (18.8887, 40.38368, 1.5, 0.3, 1.15589, 19.50588, 30.040478),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    27: (0.0, 6.15332e-05, -2.11407e-07, 7.47121e-10, -1.12141e-12),
    30: (0.0, -1.68999e-05, 1.65258e-07, -4.68439e-10, 7.74341e-13),
}  # fmt: skip


def rows(d5, d13, d21, d27, d30, d34):
    """Surfaces 1 to 34: radius, thickness, index."""
    return [
        (200.0, 2.0, 1.84666),  # 1
        (112.4996, 4.3442, 1.48749),
        (642.3642, 0.1, None),
        (64.3082, 6.0839, 1.48749),
        (1033.4518, d5, None),  # 5
        (91.5822, 1.2, 1.816),
        (16.7434, 5.0969, None),
        (-135.4549, 1.1, 1.670176),
        (31.8729, 0.1, None),
        (24.8799, 4.1715, 1.84666),  # 10
        (-336.6794, 1.4309, None),
        (-32.2164, 1.0, 1.816),
        (-277.8484, d13, None),
        (INF, 2.0, None),
        (41.4933, 2.7587, 1.8485),  # 15
        (-1372.9949, 0.5, None),
        (55.1173, 0.9, 1.847939),
        (24.3945, 4.0805, 1.586546),
        (-76.2325, 1.8582, None),
        (-25.5665, 1.0, 1.847872),  # 20
        (-37.7016, d21, None),
        (46.4011, 6.1027, 1.816),
        (-43.4919, 1.0, 1.847083),
        (397.5382, 0.1, None),
        (28.7499, 1.1, 1.85026),  # 25
        (18.0, 11.1086, 1.48749),
        (-25.6478, d27, None),
        (-713.8966, 3.6653, 1.84666),
        (-42.0, 1.0, 1.796882),
        (31.7158, d30, None),  # 30
        (-19.7135, 1.4, 1.536206),
        (-42.7591, 0.1, None),
        (217.194, 3.3164, 1.68376),
        (-160.0, d34, None),  # 34
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US12339428B2/example-11")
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
lens = build(table, epd=epd, angle=43.5247)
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
