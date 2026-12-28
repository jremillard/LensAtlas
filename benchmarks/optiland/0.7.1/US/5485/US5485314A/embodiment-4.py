"""US5485314A/embodiment-4: zoom lens, 7 elements, 28.8 to 77.6 mm, f/3.4 to 5.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8

POSITIONS = {  # focal length, F-number, d5, d13
    1: (28.8, 3.4, 39.2856, 42.8187),
    2: (50, None, 13.4711, 58.9639),
    3: (77.6, 5.8, 0.9985, 79.9811),
}

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    3: (-0.3431, -4.309e-06, -1.4986e-08, 2.6086e-11, -2.6365e-13),
}


def rows(d5, d13):
    """Surfaces 1 to 14: radius, thickness, (index, Abbe number)."""
    return [
        (97.086, 2.2, (1.77279, 49.5)),  # 1
        (19.5, 0.03, (1.49712, 55.9)),
        (16.891, 7.81, None),
        (26.633, 3.8, (1.80458, 25.5)),
        (42.414, d5, None),  # 5
        (25.554, 4.1, (1.64, 60)),
        (-186.207, 0.73, None),
        (INF, 0.67, None),  # 8: stop
        (22.446, 3.45, (1.5168, 64.1)),
        (267.68, 0.7, None),  # 10
        (-61.313, 6.85, (1.79504, 28.6)),
        (18.917, 1.35, None),
        (141.576, 2.45, (1.64831, 33.7)),
        (-29.366, d13, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US5485314A/embodiment-4")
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
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


# Where the F-number is not given, 4 is used. No result depends on it.
out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    lens = build(rows(*spaces), focal / (f_number or 4))
    out[f"f_{position}"] = value(lens.paraxial.f2())
print(json.dumps(out))
