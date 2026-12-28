"""US10078202B2/data-3: zoom lens, 23 elements, 72 to 194 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 23

POSITIONS = {  # focal length, F-number, half field, d6, d10, d17, d22
    1: (72.0, 2.9, 16.72, 6.07, 1.58, 27.81, 24.28),
    2: (135.0, 2.9, 9.1, 28.77, 10.02, 14.31, 6.63),
    3: (194.0, 2.9, 6.36, 35.89, 13.58, 1.5, 8.76),
}


def rows(d6, d10, d17, d22):
    """Surfaces 1 to 42: radius, thickness, (index, Abbe number)."""
    return [
        (260.497, 1.8, (1.66998, 39.3)),  # 1
        (102.643, 2.46, None),
        (127.212, 9.44, (1.497, 81.5)),
        (-293.06, 0.15, None),
        (70.63, 7.44, (1.497, 81.5)),  # 5
        (176.032, d6, None),
        (50.616, 1.8, (1.84666, 23.8)),
        (41.457, 1.34, None),
        (47.563, 8.38, (1.497, 81.5)),
        (-2245.257, d10, None),  # 10
        (406.968, 1.2, (1.804, 46.6)),
        (31.902, 7.56, None),
        (-84.845, 1.26, (1.497, 81.5)),
        (35.177, 5.33, (1.84666, 23.8)),
        (428.147, 3.13, None),  # 15
        (-51.892, 1.2, (1.804, 46.6)),
        (-1119.967, d17, None),
        (302.829, 4.41, (1.804, 46.6)),
        (-79.565, 0.15, None),
        (271.705, 5.79, (1.497, 81.5)),  # 20
        (-47.922, 1.2, (1.834, 37.2)),
        (-182.549, d22, None),
        (INF, 0.39, None),  # 23: stop
        (57.816, 4.12, (1.7725, 49.6)),
        (158.49, 0.15, None),  # 25
        (46.013, 3.45, (1.7725, 49.6)),
        (64.518, 2.7, None),
        (228.641, 4.55, (1.74, 28.3)),
        (32.997, 6.0, (1.497, 81.5)),
        (-631.865, 2.0, None),  # 30
        (149.773, 4.77, (1.80518, 25.4)),
        (-55.853, 1.2, (1.59551, 39.2)),
        (35.64, 4.29, None),
        (-65.84, 1.2, (1.744, 44.8)),
        (-236.28, 6.58, None),  # 35
        (439.133, 4.93, (1.8061, 40.9)),
        (-65.85, 0.28, None),
        (188.617, 8.53, (1.48749, 70.2)),
        (-31.75, 1.5, (1.834, 37.2)),
        (-7114.924, 8.76, None),  # 40
        (72.198, 4.6, (1.834, 37.2)),
        (268.078, 54.26, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10078202B2/data-3")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == STOP,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
for position, (focal, f_number, angle, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
