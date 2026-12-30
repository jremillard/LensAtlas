"""Zoom projection lens, 13 elements, 15.89 to 30.7 mm, f/2.29 to 3.28. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12  # not given in the patent
EPD = 0.8  # no value depends on it

POSITIONS = {  # d2, d11, d23, d25
    1: (1.63, 23.77, 34.01, 0.4894601),
    2: (4.99, 8.59, 45.83, 0.4880798),
    3: (1.02, 1.05, 57.33, 0.4968488),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-22.3499, 3.75794e-05, -9.27548e-08, 5.35782e-10, -1.97311e-12, 4.00087e-15),
    18: (-46.3244, 4.65016e-05, 2.39299e-08, 2.66882e-10, 0.0, 0.0),
}  # fmt: skip


def rows(d2, d11, d23, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (246.129, 2.44, 1.5168),  # 1
        (-202.205, d2, None),
        (58.275, 2.01, 1.8061),
        (14.052, 5.12, None),
        (-45.823, 2.31, 1.8042),  # 5
        (51.408, 11.06, 1.75211),
        (-44.515, 1.79, None),
        (-15.921, 3.22, 1.8042),
        (-35.476, 0.25, None),
        (289.65, 3.0, 1.60342),  # 10
        (-50.668, d11, None),
        (20.681, 6.0, 1.48749),
        (-150.679, 0.23, None),
        (36.631, 3.92, 1.497),
        (-112.554, 2.06, None),  # 15
        (-50.572, 1.2, 1.7995),
        (32.212, 3.11, 1.5425),
        (-313.756, 4.81, None),
        (-124.163, 1.36, 1.7859),
        (26.121, 5.98, 1.48749),  # 20
        (-32.159, 0.2, None),
        (-354.8, 4.1, 1.497),
        (-29.207, d23, None),
        (INF, 3.0, 1.48745),
        (INF, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7495842B2/table-5")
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
