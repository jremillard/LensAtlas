"""Camera lens, 13 elements, 235 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d10, d15
    1: (INF, 2.39, 16.33),
    2: (1774.95, 11.331, 7.39),
}

ASPHERES = {  # surface: K, A4, A6
    21: (0.0, 6.4731e-07, -4.5499e-10),
    22: (0.0, 3.4257e-08, -4.77374e-10),
}  # fmt: skip


def rows(d10, d15):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (104.188, 12.746, 1.4952),  # 1
        (-195.766, 0.335, None),
        (96.53, 11.551, 1.4952),
        (-1140.836, 3.0, None),
        (-219.508, 2.947, 1.6942),  # 5
        (114.371, 62.136, None),
        (-5074.082, 1.992, 1.65446),
        (-342.859, 1.075, None),
        (65.7, 3.186, 1.60331),
        (127.711, d10, None),  # 10
        (-581.189, 5.178, 1.71736),
        (-56.751, 1.474, 1.60311),
        (97.769, 3.0, None),
        (-171.507, 1.354, 1.67),
        (70.351, d15, None),  # 15
        (INF, 1.0, None),
        (180.137, 2.5, 1.6968),
        (-285.988, 2.0, None),
        (50.754, 6.0, 1.5817),
        (-76.544, 1.2, 1.80741),  # 20
        (-242.222, 1.144, None),
        (95.286, 4.0, 1.7725),
        (36.589, 5.0, None),
        (-55.333, 2.0, 1.7106),
        (-45.886, 7.392, None),  # 25
        (INF, 1.434, 1.5168),
        (INF, 62.666085, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6512633B2/embodiment-2")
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
