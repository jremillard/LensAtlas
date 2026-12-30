"""Zoom lens, 5 elements, 28.54 to 54.96 mm, f/4.65 to 8.95. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d11
    1: (7.98702, 7.98199),
    2: (4.4769, 19.07382),
    3: (2.09682, 33.55542),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -0.00028977, -5.9615e-06, -8.2693e-08, 7.1913e-11),
    4: (0.0, 8.7209e-05, -3.9321e-06, 9.9717e-08, -4.0327e-11),
    8: (0.0, 0.00019347, 3.2239e-06, -1.063e-07, 1.5554e-10),
    9: (0.0, 8.6932e-06, 2.7178e-06, -1.1459e-07, -5.3802e-11),
}  # fmt: skip


def rows(d7, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (-188.7997, 1.0, 1.84666),  # 1
        (62.9436, 0.4308, None),
        (18.2226, 1.5, 1.58423),
        (17.5599, 3.4811, None),
        (56.4289, 2.8, 1.51633),  # 5
        (-9.0351, 1.0, None),
        (INF, d7, None),
        (-21.0489, 1.7777, 1.49241),
        (-17.8258, 4.8812, None),
        (-7.5554, 1.2, 1.741),  # 10
        (-20.2518, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6333824B1/embodiment-3")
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
