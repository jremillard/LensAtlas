"""Zoom projector lens 350 to 700 mm, F/4.5, with plastic aspheres, for a flat display. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 20
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d11, d19
    1: (8.5645, 204.7524, -149.3006),
    2: (64.4775, 0.2, -0.6612),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    7: (0.0, -3.4433e-08, -1.795e-12, 3.6124e-16, -1.1122e-19, 1.3025e-23, -5.2557e-28),
    13: (0.0, -1.5099e-08, -1.5738e-12, -1.0528e-16, -5.2941e-21, -3.1255e-25, -1.6262e-29),
    18: (0.0, -1.3605e-07, -9.4245e-12, 7.0024e-16, -3.0411e-19, 2.0568e-23, -1.3422e-27),
}  # fmt: skip


def rows(d5, d11, d19):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (INF, 15.0, None),  # 1
        (1284.4359, 14.0, 1.58482),
        (169.8491, 24.41682, None),
        (212.1903, 34.0, 1.51872),
        (-286.4625, d5, None),  # 5
        (-208.7216, 9.0, 1.49354),
        (669.6813, 0.2, None),
        (439.5682, 11.0, 1.49354),
        (125.8011, 6.58892, None),
        (144.1627, 14.0, 1.76859),  # 10
        (260.0031, d11, None),
        (153.0303, 24.0, 1.49354),
        (903.3169, 0.2, None),
        (218.9853, 25.89357, 1.51872),
        (-342.6197, 3.08925, None),  # 15
        (-260.5514, 14.0, 1.81265),
        (-2867.9861, 88.59519, None),
        (-371.4034, 15.0, 1.49354),
        (-1102.947, d19, None),
        (INF, 489.9855, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5313330A/example-6")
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
print(json.dumps(out))
