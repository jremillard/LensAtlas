"""Zoom lens, 10 elements, 36.496 to 101.985 mm, f/3.12 to 6.33. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d18
    1: (30.17, 8.12905),
    2: (12.415, 18.75381),
    3: (1.795, 36.51253),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (-0.060693, -1.747204e-06, -1.219325e-08, 1.161183e-10, -1.720309e-14),
    11: (16.956051, -4.631422e-06, 9.861092e-09, 6.670963e-10, -1.069999e-11),
    15: (-2.763672, 2.439264e-06, 4.534996e-08, 1.219346e-09, -2.231143e-11),
    16: (-0.04623, 1.114557e-05, 2.040012e-07, -1.691015e-09, 9.44247e-12),
}  # fmt: skip


def rows(d4, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (-132.697, 0.811, 1.883),  # 1
        (29.272, 2.023, None),
        (32.595, 3.738, 1.82359),
        (134.613, d4, None),
        (18.131, 6.338, 1.62203),  # 5
        (-38.166, 0.8, 1.87092),
        (-334.457, 0.715, None),
        (INF, 1.0, None),
        (18.398, 3.952, 1.497),
        (531.439, 2.276, None),  # 10
        (-76.803, 0.8, 1.87296),
        (13.536, 0.351, None),
        (15.229, 8.987, 1.58735),
        (-13.045, 0.8, 1.75325),
        (-40.214, 15.384, None),  # 15
        (-13.021, 0.8, 1.497),
        (227.475, 3.068, 1.64854),
        (-59.992, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5182673A/embodiment-1")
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
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
