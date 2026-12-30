"""Zoom illuminator for a fluorescence stereo microscope, 10 elements, 5.14 to 77.81 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.48  # um
STOP = 1  # not given in the patent
EPD = 0.26  # no value depends on it

POSITIONS = {  # d3, d7, d27
    1: (43.12143, 120.32981, 15.37539),
    2: (124.52958, 38.92167, 16.93431),
    3: (154.62861, 8.82263, 17.23433),
}

ASPHERES = {  # surface: K, A4, A6, A8
    26: (-0.3326, -4.0808e-06, 2.5421e-08, -5.4149e-11),
}  # fmt: skip


def rows(d3, d7, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (86.644, 4.0, 1.49267),  # 1
        (INF, 24.7, None),
        (INF, d3, None),
        (INF, 5.0, 1.49267),
        (-53.984, 2.0, None),  # 5
        (53.984, 5.0, 1.49267),
        (INF, d7, None),
        (INF, 6.0, 1.52955),
        (INF, 8.0, None),
        (INF, 3.5, 1.49267),  # 10
        (-17.93, 28.0, None),
        (37.291, 3.5, 1.49267),
        (-51.881, 68.688, None),
        (-28.981, 6.0, 1.52236),
        (-20.981, 8.7, None),  # 15
        (INF, 4.0, 1.52967),
        (INF, 0.6, None),
        (INF, 4.0, 1.52967),
        (INF, 8.0, None),
        (-30.1125, 3.0, 1.61799),  # 20
        (57.8565, 3.5, None),
        (112.8286, 15.9968, 1.52802),
        (-29.8272, 0.3, None),
        (33.6183, 9.6778, 1.49752),
        (76.0179, 0.2, None),  # 25
        (17.5066, 12.9515, 1.80953),
        (47.0729, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6809861B2/table-1-1-illumination")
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
