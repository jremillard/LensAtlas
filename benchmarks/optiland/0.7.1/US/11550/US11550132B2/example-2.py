"""Projection zoom lens, 12 elements, 5.8 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.29  # no value depends on it

POSITIONS = {  # d22
    1: (3.06,),
    2: (3.03,),
    3: (3.1,),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    7: (0.0, 0.00014213, -6.5842e-07, 2.5622e-09, -7.4638e-12, -1.8508e-15),
    8: (-0.6414, 9.2467e-05, -8.4732e-07, 5.8566e-10, 0.0, 0.0),
    15: (-0.595, -2.6157e-05, -1.095e-07, -3.5277e-11, 0.0, 0.0),
    16: (-1.3452, -4.1759e-06, -8.696e-08, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d22):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (38.643, 2.4, 1.91082),  # 1
        (23.151, 7.63, None),
        (31.295, 1.8, 1.816),
        (16.762, 8.0, None),
        (56.489, 2.0, 1.62041),  # 5
        (17.145, 2.0, None),
        (22.999, 3.0, 1.53116),
        (14.719, 24.38, None),
        (88.189, 5.6, 1.59551),
        (-13.469, 1.4, 1.744),  # 10
        (-56.013, 8.0, None),
        (84.722, 3.2, 1.84666),
        (-84.972, 0.71, None),
        (INF, 15.0, None),
        (-184.909, 3.5, 1.82115),  # 15
        (-17.441, 0.2, None),
        (-27.278, 1.3, 1.84666),
        (15.804, 9.23, 1.497),
        (-15.804, 1.2, 1.7552),
        (-25.773, 0.2, None),  # 20
        (66.036, 9.42, 1.48749),
        (-19.663, d22, None),
        (INF, 23.0, 1.51633),
        (INF, 3.02, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11550132B2/example-2")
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
