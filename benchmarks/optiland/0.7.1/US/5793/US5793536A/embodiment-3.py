"""Zoom lens, 10 elements, 1 to 2.366 mm, f/3.61 to 5.66. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.05  # no value depends on it

POSITIONS = {  # d7, d18, d19
    1: (1.70279, -0.00945, 1.97795),
    2: (0.52436, 0.28182, 2.51888),
    3: (0.06061, 0.55307, 3.02242),
}

ASPHERES = {  # surface: K, A4
    3: (-0.8043, 0.16357),
}  # fmt: skip


def rows(d7, d18, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (3.3998, 0.1037, 1.80218),  # 1
        (1.2196, 0.0018, 1.50625),
        (0.9551, 0.7632, None),
        (-139.4779, 0.0976, 1.796681),
        (1.3282, 0.26, None),  # 5
        (1.8337, 0.2744, 1.7552),
        (-153.7854, d7, None),
        (3.9286, 0.1403, 1.5168),
        (-5.683, 0.0061, None),
        (1.0989, 0.1646, 1.51823),  # 10
        (3.8558, 0.122, None),
        (INF, 0.0305, None),
        (1.2621, 0.3997, 1.51823),
        (-1.3576, 0.122, 1.834),
        (0.9562, 0.061, None),  # 15
        (2.0528, 0.061, 1.834),
        (0.9714, 0.3049, 1.5168),
        (-1.1079, d18, None),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5793536A/embodiment-3")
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
