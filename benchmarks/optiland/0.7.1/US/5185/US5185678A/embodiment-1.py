"""Zoom lens, 18 elements, 28.8 to 195 mm, f/4.1 to 5.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d14, d23, d32, d34
    1: (0.6, 19.65, 4.8, 1.5, 40.38894),
    2: (23.788, 9.411, 1.3, 5.0, 54.625684),
    3: (38.538, 0.8, 0.8, 5.5, 64.241389),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    28: (0.0, -4.2582e-05, -4.9696e-08, -7.7675e-10, 4.4972e-12, -3.2668e-15),
}  # fmt: skip


def rows(d5, d14, d23, d32, d34):
    """Surfaces 1 to 34: radius, thickness, index."""
    return [
        (142.009, 2.0, 1.84666),  # 1
        (63.0, 9.0, 1.67),
        (-421.628, 0.15, None),
        (42.081, 5.8, 1.618),
        (92.583, d5, None),  # 5
        (83.645, 1.2, 1.85),
        (15.0, 5.2, None),
        (-243.241, 2.5, 1.7985),
        (-36.067, 1.1, 1.7725),
        (27.207, 0.2, None),  # 10
        (21.566, 3.0, 1.75),
        (7429.417, 1.3, None),
        (-24.041, 1.1, 1.7545),
        (-85.519, d14, None),
        (INF, 1.0, None),  # 15
        (24.641, 3.0, 1.51728),
        (-105.581, 0.12, None),
        (39.937, 2.0, 1.5168),
        (239.384, 0.12, None),
        (40.841, 2.5, 1.51823),  # 20
        (197.755, 1.2, None),
        (-36.971, 1.2, 1.84666),
        (-296.208, d23, None),
        (62.284, 2.0, 1.59551),
        (-214.492, 0.2, None),  # 25
        (74.062, 2.0, 1.5168),
        (-50.848, 3.0, None),
        (-305.73, 0.035, 1.5179),
        (-305.73, 1.2, 1.834),
        (21.472, 1.0, None),  # 30
        (27.892, 3.0, 1.54072),
        (-44.997, d32, None),
        (-26.77, 1.5, 1.58913),
        (-63.747, d34, None),  # 34
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5185678A/embodiment-1")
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
