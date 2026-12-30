"""Zoom lens, 9 elements, 25.5 to 48.8 mm, f/4.06 to 5.61. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d9, d18
    1: (24.10513, 3.25788, 45.02332),
    2: (10.84621, 3.25788, 54.4132),
    3: (0.78189, 3.25788, 68.05323),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.4557, -7.3809e-10, 3.5998e-14, -4.7697e-12, 1.85e-14),
}  # fmt: skip


def rows(d6, d9, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (69.7006, 2.6507, 1.6935),  # 1
        (15.5924, 5.85, None),
        (38.6054, 2.3412, 1.79631),
        (22.9736, 4.4493, None),
        (24.0781, 4.0233, 1.73037),  # 5
        (51.4787, d6, None),
        (122.0187, 1.0, 1.78797),
        (42.4317, 1.7, 1.59318),
        (-43.6905, d9, None),
        (INF, 0.1, None),  # 10
        (20.5921, 5.5, 1.54813),
        (-57.9038, 1.2, None),
        (-26.3136, 7.2, 1.75692),
        (26.88, 1.75, None),
        (-89.8671, 2.7159, 1.59318),  # 15
        (-18.0462, 0.7, None),
        (-49.3392, 2.0333, 1.49782),
        (-29.2451, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5715097A/embodiment-3")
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
