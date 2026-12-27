"""US11899190B2/example-1: zoom lens, 11 elements, 20.805 to 57.632 mm, f/3.56 to 5.82. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d2, d9, d17, d19
    1: (20.8055, 3.55615, 46.5161, 0.5, 19.8796, 3.3822, 11.9161),
    2: (34.6275, 4.51096, None, 8.1168, 8.5912, 5.5637, 21.6852),
    3: (57.6324, 5.81812, None, 22.5853, 2.4765, 6.856, 36.6921),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    11: (0.0, -4.06579e-07, -1.51085e-07, -1.30108e-10, 9.76551e-13, -2.89506e-13, 0.0),
    12: (0.0, 3.76357e-05, -2.51451e-07, 2.94985e-09, -5.5388e-11, 0.0, 0.0),
    18: (0.0, 2.76685e-04, -4.52645e-06, 5.61616e-08, -3.12569e-10, 4.54348e-13, -3.13535e-15),
    19: (0.0, 2.76186e-04, -3.93458e-06, 2.41588e-08, 5.03343e-10, -1.15334e-11, 6.90534e-14),
}  # fmt: skip


def rows(d2, d9, d17, d19):
    """Surfaces 1 to 21: radius, thickness, (index, Abbe number)."""
    return [
        (74.8474, 4.2394, (1.58913, 61.3)),  # 1
        (452.2494, d2, None),
        (52.1142, 1.1, (2.001, 29.1)),
        (14.9198, 9.2831, None),
        (-54.187, 3.575, (1.59283, 68.6)),  # 5
        (17.8952, 8.74, (1.85883, 30)),
        (-40.0279, 0.5866, None),
        (-30.763, 0.8, (1.834, 37.3)),
        (712.1901, d9, None),
        (INF, 1.4, None),  # 10: stop
        (18.5534, 3.54, (1.80998, 40.9)),
        (66.9979, 0.801, None),
        (35.5905, 3.1266, (1.497, 81.6)),
        (-35.5905, 1.8733, None),
        (INF, 0.6, (1.8061, 33.3)),  # 15
        (10.2222, 4.7846, (1.497, 81.6)),
        (-24.6199, d17, None),
        (-27.5564, 1.1833, (1.58313, 59.5)),
        (191.0158, d19, None),
        (-47.0454, 2.6843, (1.92286, 20.9)),  # 20
        (-34.6132, 21.4551, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11899190B2/example-1")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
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
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == STOP,
            **extra,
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
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
