"""Eyepiece, 4 elements, 16.33 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.82  # no value depends on it

POSITIONS = {  # d8
    1: (14.456,),
    2: (15.262,),
    3: (13.656,),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -0.0001799, -2.918e-06, 2.131e-07, -2.541e-09),
    3: (0.0, -6.763e-05, -1.996e-06, 1.147e-07, -1.439e-09),
    4: (0.0, 0.0004375, 1.453e-06, 7.849e-08, -1.053e-09),
    5: (0.0, 0.0005088, 5.31e-06, -1.182e-07, 1.359e-09),
    8: (0.0, 0.00012, 7.596e-07, -8.277e-09, 1.195e-10),
}  # fmt: skip


def rows(d8):
    """Surfaces 1 to 9: radius, thickness, index."""
    return [
        (-9.831, 5.703, 1.63278),  # 1
        (-12.822, 0.102, None),
        (16.792, 5.489, 1.52538),
        (-9.121, 1.549, None),
        (-8.32, 1.734, 1.63278),  # 5
        (-368.548, 1.124, None),
        (-45.886, 4.62, 1.52538),
        (-9.979, d8, None),
        (INF, 0.0, None),  # 9
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9715085B2/embodiment-6")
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
out["dioptre_1"] = None  # this program cannot calculate it
out["dioptre_2"] = None  # this program cannot calculate it
out["dioptre_3"] = None  # this program cannot calculate it
print(json.dumps(out))
