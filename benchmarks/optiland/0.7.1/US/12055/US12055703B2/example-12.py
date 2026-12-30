"""Eyepiece for an electronic viewfinder, 5 elements, 22.57 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d10
    1: (4.392, 5.259),
    2: (5.24, 4.411),
    3: (5.927, 3.724),
}

ASPHERES = {  # surface: K, A4, A6, A8
    4: (0.0, 0.000326544, -2.58067e-05, 0.0),
    6: (-0.504712, 0.000155251, 8.71566e-07, 0.0),
    7: (-1.24408, -0.000160114, 0.0, 0.0),
    10: (-2.37653, -0.00015624, 1.01492e-06, -2.12223e-09),
    11: (0.0, -0.000120623, 1.29036e-06, 0.0),
}  # fmt: skip


def rows(d4, d10):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (INF, 0.7, 1.5168),  # 1
        (INF, 1.8825, None),
        (INF, 1.5, 1.48749),
        (25.8763, d4, None),
        (-4.657, 1.4986, 1.74397),  # 5
        (-4.2025, 2.0916, None),
        (-5.5419, 2.0, 1.6819),
        (16.0227, 1.2716, None),
        (15.117, 1.5004, 1.64838),
        (-10.6245, d10, None),  # 10
        (18.6506, 1.0, 1.56069),
        (INF, 19.0, None),
        (INF, 0.0, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12055703B2/example-12")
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
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["dioptre_1"] = None  # this program cannot calculate it
out["dioptre_2"] = None  # this program cannot calculate it
out["dioptre_3"] = None  # this program cannot calculate it
print(json.dumps(out))
