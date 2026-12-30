"""Zoom lens, 16 elements, 11.2996 to 19.3194 mm, f/4.61296 to 5.68446. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16
EPD = 0.56  # no value depends on it

POSITIONS = {  # d10, d16, d19, d21, d23, d28, d30
    1: (30.4632, 2.76367, 1.5, 1.80903, 13.6245, 15.10303, 0.101662),
    2: (13.8849, 2.80224, 1.5, 2.00882, 10.5768, 22.59384, 0.102354),
    3: (2.0, 4.56673, 1.5, 6.09908, 8.99828, 29.63121, 0.103946),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.7131, 1.03e-05, 2.72e-08, -1.1e-10, 8.6e-13),
    4: (11.1204, 1.25e-06, -1.11e-08, 1.38e-10, -2.23e-13),
    25: (0.0, 2.71e-05, 7.25e-08, -6.06e-10, 6.36e-12),
}  # fmt: skip


def rows(d10, d16, d19, d21, d23, d28, d30):
    """Surfaces 1 to 30: radius, thickness, index."""
    return [
        (42.2613, 2.4, 1.7725),  # 1
        (16.1746, 0.2, 1.56093),
        (13.0027, 10.79, None),
        (99.2765, 0.2, 1.55389),
        (91.8259, 1.5, 1.7725),  # 5
        (21.4633, 4.89, None),
        (120.0, 1.3, 1.7725),
        (59.6747, 7.41, None),
        (43.1309, 3.59, 1.71736),
        (-750.0, d10, None),  # 10
        (23.8089, 1.88, 1.5168),
        (101.019, 2.23, None),
        (-114.581, 0.8, 1.91082),
        (-40.4733, 1.43, 1.72825),
        (-52.685, 1.28, None),  # 15
        (INF, d16, None),
        (26.5144, 2.55, 1.53172),
        (-14.8795, 0.9, 1.90366),
        (-32.8111, d19, None),
        (-1986.21, 0.8, 1.91082),  # 20
        (21.4616, d21, None),
        (19.6202, 1.79, 1.5168),
        (103.813, d23, None),
        (-59.9998, 1.56, 1.5311),
        (-33.5052, 0.5, None),  # 25
        (34.3198, 0.8, 1.91082),
        (15.1432, 5.39, 1.48749),
        (-259.404, d28, None),
        (INF, 2.0, 1.5168),
        (INF, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12386159B2/example-3")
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
