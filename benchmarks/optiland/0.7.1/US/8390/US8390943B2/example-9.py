"""Camera lens, 7 elements, 18.26 mm, f/2.89. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.86  # no value depends on it

POSITIONS = {  # object distance, d12, d14
    1: (INF, 2.49, 15.38),
    2: (149.97, 6.63, 11.24),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (16.282, 4.4797e-08, -4.18587e-08, 0.0),
    11: (-0.143, -2.55896e-05, 6.06481e-08, -4.60179e-10),
    12: (-1.287, 1.85888e-05, 1.6878e-09, 0.0),
}  # fmt: skip


def rows(d12, d14):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (64.053, 2.0, 1.53071),  # 1
        (171.562, 0.7, None),
        (-183.02, 0.7, 1.48749),
        (11.398, 4.16, None),
        (23.95, 1.86, 1.834),  # 5
        (-79.853, 1.05, None),
        (INF, 4.71, None),
        (-9.271, 1.41, 1.75211),
        (-80.0, 5.59, 1.72916),
        (-11.558, 0.17, None),  # 10
        (29.822, 2.7, 1.58313),
        (-26.108, d12, None),
        (-322.51, 1.0, 1.84666),
        (87.0, d14, None),
        (INF, 4.05, 1.51633),  # 15
        (INF, 2.06, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8390943B2/example-9")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_2"] = focus(lens)
print(json.dumps(out))
