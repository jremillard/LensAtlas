"""Zoom lens, 23 elements, 8.27 to 159.5 mm, f/1.82 to 2.47. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.41  # no value depends on it

POSITIONS = {  # d9, d18, d21
    1: (0.6829, 51.8105, 5.783),
    2: (35.8419, 10.0885, 12.346),
    3: (48.1, 5.1527, 5.0236),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-3.9187, -1.6634e-07, 2.3628e-11, -2.7906e-14, 8.0568e-18),
    15: (0.0, -1.2873e-05, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d9, d18, d21):
    """Surfaces 1 to 41: radius, thickness, index."""
    return [
        (-338.098, 1.9, 1.80518),  # 1
        (176.389, 2.35, None),
        (149.303, 0.11, 1.49521),
        (149.303, 12.5, 1.43875),
        (-168.564, 7.12, None),  # 5
        (106.006, 10.5, 1.59319),
        (-334.501, 0.09, None),
        (57.807, 8.9, 1.59319),
        (212.218, d9, None),
        (84.275, 0.81, 1.90265),  # 10
        (12.677, 5.2, None),
        (-83.378, 4.8, 1.86074),
        (-15.865, 0.81, 1.80411),
        (29.559, 0.18, 1.49521),
        (29.559, 0.1, None),  # 15
        (21.07, 5.5, 1.6175),
        (-17.717, 0.81, 1.86994),
        (-365.556, d18, None),
        (-27.543, 0.81, 1.84042),
        (51.0, 3.2, 1.86074),  # 20
        (-138.389, d21, None),
        (-105.322, 4.7, 1.5168),
        (-30.168, 0.1, None),
        (54.182, 5.2, 1.5186),
        (-115.102, 0.1, None),  # 25
        (50.239, 6.7, 1.4645),
        (-54.0, 2.0, 1.86994),
        (561.007, 38.25, None),
        (41.485, 6.1, 1.4645),
        (-45.254, 0.7, None),  # 30
        (-55.06, 1.5, 1.86994),
        (27.738, 7.0, 1.5168),
        (-57.22, 0.1, None),
        (78.228, 6.1, 1.58144),
        (-27.233, 1.5, 1.86994),  # 35
        (-4389.24, 0.1, None),
        (35.109, 5.5, 1.4645),
        (-68.189, 10.0, None),
        (INF, 30.0, 1.60342),
        (INF, 16.2, 1.5168),  # 40
        (INF, 1.27, None),  # 41
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5579172A/table-13")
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
