"""Camera lens, 10 elements, 0.593 mm, f/3.66. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.03  # no value depends on it

POSITIONS = {  # object distance, d5, d7
    1: (12.0, 0.3, 0.87),
    2: (2.3, 0.73415, 0.43585),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-3.9794, 1.7134, -3.73, 7.508, -5.6418, -1.6099e-08),
    6: (0.0, -0.12803, 0.0, 0.0, 0.0, 0.0),
    7: (0.0, -0.10352, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d7):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (INF, 0.3, 1.883),  # 1
        (0.6059, 0.5726, None),
        (-2.2791, 0.3, 1.7725),
        (2.2, 0.6, 1.84666),
        (-5.1712, d5, None),  # 5
        (1.1177, 0.5146, 1.51633),
        (1.2614, d7, None),
        (2.4878, 0.38, 1.72916),
        (INF, 0.1, None),
        (INF, 0.1, None),  # 10
        (1.7, 0.25, 1.80518),
        (1.0712, 0.5, 1.497),
        (INF, 0.2, None),
        (1.4815, 0.7, 1.497),
        (-0.9675, 0.4036, 1.883),  # 15
        (-9.2037, 0.2, None),
        (INF, 0.4, 1.494),
        (INF, 0.7801, None),
        (1.6195, 0.6259, 1.6968),
        (INF, 0.3, 1.51633),  # 20
        (INF, 0.0264, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12066603B2/example-14")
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
