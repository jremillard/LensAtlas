"""US11294158B2/example-2: zoom lens, 26 elements, 80.04 to 241.722 mm, f/2.76 to 3.35. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 29

POSITIONS = {  # focal length, F-number, half field, d15, d23, d28, d34
    1: (80.04, 2.76, 16.1, 1.298, 33.578, 20.781, 21.387),
    2: (241.722, 3.35, 5.3, 58.696, 0.991, 6.177, 11.18),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 4.2682415e-08, -2.2542646e-12, 3.1353656e-15, -9.9653872e-19, 1.0844131e-22),
    14: (0.0, -7.8741326e-08, -5.4186755e-12, -2.4116194e-15, 2.5484841e-19, -1.3512486e-22),
}  # fmt: skip


def rows(d15, d23, d28, d34):
    """Surfaces 1 to 47: radius, thickness, (index, Abbe number)."""
    return [
        (635.15805, 2.9, (1.48749, 70.24)),  # 1
        (76.88429, 1.927, None),
        (79.87321, 9.658, (1.85, 27.03)),
        (173.99971, 8.207, None),
        (-424.51509, 2.5, (1.90265, 35.77)),  # 5
        (184.06981, 1.5, None),
        (181.69597, 10.492, (1.53775, 74.7)),
        (-202.61114, 0.12, None),
        (135.41034, 2.46, (1.80518, 25.46)),
        (105.19566, 21.71, None),  # 10
        (103.51244, 2.5, (1.84666, 23.8)),
        (74.84931, 13.887, (1.437, 95.1)),
        (-547.07592, 0.12, None),
        (79.00358, 9.16, (1.53775, 74.7)),
        (411.30161, d15, None),  # 15
        (113.43496, 6.819, (1.71736, 29.52)),
        (-91.18431, 0.81, (1.437, 95.1)),
        (85.48627, 3.541, None),
        (2230.66576, 0.71, (1.804, 46.53)),
        (32.68367, 4.613, (1.80518, 25.46)),  # 20
        (69.27881, 5.885, None),
        (-52.73542, 0.7, (1.90043, 37.37)),
        (202.51249, d23, None),
        (208.2664, 4.231, (1.8485, 43.79)),
        (-116.75928, 0.12, None),  # 25
        (265.79196, 4.225, (1.53775, 74.7)),
        (-105.50772, 0.8, (1.84666, 23.78)),
        (-1295.05263, d28, None),
        (INF, 1.014, None),  # 29: stop
        (91.13147, 4.004, (1.56883, 56.04)),  # 30
        (INF, 0.12, None),
        (63.52914, 9.715, (1.53775, 74.7)),
        (-53.46656, 0.8, (1.90043, 37.37)),
        (130.97903, d34, None),
        (126.75636, 0.8, (1.59282, 68.62)),  # 35
        (91.92086, 6.327, (1.5927, 35.31)),
        (-67.66397, 0.223, None),
        (45.62627, 6.268, (1.53775, 74.7)),
        (-264.19931, 0.7, (1.8485, 43.79)),
        (42.03909, 3.185, None),  # 40
        (134.84179, 2.792, (1.56883, 56.04)),
        (-300.55752, 26.75, None),
        (-33.81179, 0.71, (1.437, 95.1)),
        (145.70721, 3.111, (1.84661, 23.88)),
        (-359.1532, 1.0, None),  # 45
        (INF, 2.62, (1.51633, 64.14)),
        (INF, 37.368, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11294158B2/example-2")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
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
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == STOP,
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
for position, (focal, f_number, angle, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
