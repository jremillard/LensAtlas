"""Camera lens, 9 elements, 0.75 mm, f/3.63. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.037  # no value depends on it

POSITIONS = {  # object distance, d4, d8
    1: (15.8, 0.60084, 1.02333),
    2: (2.62, 1.19477, 0.4294),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-2.2853, 0.13338, 0.025305, -0.042323, 0.026226, -1.2684e-09),
    7: (0.0, -0.06441, 0.0, 0.0, 0.0, 0.0),
    8: (0.0, -0.092071, 0.0, 0.0, 0.0, 0.0),
    18: (0.0, -0.01399, 0.012717, 0.00019476, 0.0, 0.0),
    19: (0.0, 0.024646, 0.0041843, 0.0077537, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d8):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (INF, 0.25, 1.883),  # 1
        (1.1014, 0.7055, None),
        (4.9262, 0.25, 1.883),
        (2.2, d4, None),
        (INF, 0.4, 1.494),  # 5
        (INF, 0.1, None),
        (1.8277, 0.517, 1.51633),
        (2.3331, d8, None),
        (4.0162, 0.4161, 1.95906),
        (-3.2257, 0.1, None),  # 10
        (INF, 0.1, None),
        (-1.5381, 0.25, 1.883),
        (2.2458, 0.54, 1.48749),
        (-1.3, 0.2, None),
        (-9.0844, 0.8, 1.497),  # 15
        (-1.2998, 0.25, 1.84666),
        (-5.5081, 0.1, None),
        (3.9469, 0.9447, 1.497),
        (-1.6844, 0.65, None),
        (INF, 0.2, 1.51633),  # 20
        (INF, 0.2, None),
        (INF, 4.3, 1.63854),
        (INF, 0.35, 1.51633),
        (INF, 0.0428, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12066603B2/example-10")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
lens = build(table, distance=distance)
out["m_1"] = magnification(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["m_2"] = magnification(lens)
print(json.dumps(out))
