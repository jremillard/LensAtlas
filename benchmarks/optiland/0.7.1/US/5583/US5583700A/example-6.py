"""Zoom lens, 21 elements, 10 to 110 mm, f/1.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 19
EPD = 0.5  # no value depends on it

POSITIONS = {  # d8, d15, d18, d39
    1: (0.88, 48.74, 1.5, 8.523082),
    2: (14.97, 32.27, 3.88, 8.515499),
    3: (30.4, 13.86, 6.86, 8.517085),
    4: (39.26, 4.67, 7.19, 8.516394),
    5: (45.08, 2.66, 3.38, 8.509759),
}

ASPHERES = {  # surface: K, A8, A10
    13: (0.0, -4.468e-10, 1.526e-12),
}  # fmt: skip


def rows(d8, d15, d18, d39):
    """Surfaces 1 to 39: radius, thickness, index."""
    return [
        (924.81, 2.5, 1.81265),  # 1
        (95.22, 6.84, None),
        (4394.05, 7.12, 1.43496),
        (-120.99, 0.15, None),
        (84.76, 14.01, 1.49845),  # 5
        (-139.82, 0.15, None),
        (51.07, 7.78, 1.69979),
        (105.33, d8, None),
        (91.51, 1.0, 1.88814),
        (18.15, 3.48, None),  # 10
        (-84.71, 0.8, 1.80811),
        (163.6, 3.21, None),
        (-17.68, 0.8, 1.77621),
        (33.42, 5.17, 1.85501),
        (-38.4, d15, None),  # 15
        (-30.83, 0.9, 1.77621),
        (50.41, 3.99, 1.85501),
        (-664.04, d18, None),
        (INF, 1.79, None),
        (-696.1, 5.33, 1.72794),  # 20
        (-38.24, 0.1, None),
        (92.97, 8.04, 1.50014),
        (-31.74, 1.4, 1.88814),
        (-93.14, 0.1, None),
        (40.2, 11.25, 1.51356),  # 25
        (-33.88, 1.5, 1.80811),
        (177.49, 13.31, None),
        (390.8, 7.79, 1.48915),
        (-41.4, 0.15, None),
        (75.89, 1.5, 1.83932),  # 30
        (24.77, 8.9, 1.48915),
        (-555.75, 0.15, None),
        (158.45, 6.98, 1.51314),
        (-40.43, 1.4, 1.83932),
        (-308.63, 0.15, None),  # 35
        (51.08, 6.78, 1.48915),
        (-86.52, 3.4, None),
        (INF, 55.5, 1.51825),
        (INF, d39, None),  # 39
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5583700A/example-6")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, 0.0, *terms],  # starts with r^2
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
print(json.dumps(out))
