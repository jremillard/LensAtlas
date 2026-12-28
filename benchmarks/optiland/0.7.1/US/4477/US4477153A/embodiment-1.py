"""US4477153A/embodiment-1: zoom lens, 11 elements, 20.5 to 34.5 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11

POSITIONS = {  # focal length, F-number, d8, d22
    1: (20.5, None, 25.31, 36.4188),
    2: (27, None, 11.19, 43.3142),
    3: (34.5, None, 1.51, 51.2696),
}

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    1: (0.0, 5.52e-06, -3.09e-09, 4.57e-12, -1.16e-15),
}


def rows(d8, d22):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (72.9, 2.1, (1.72342, 38)),  # 1
        (20.24, 8.89, None),
        (128.58, 3.78, (1.59551, 39.2)),
        (-109.49, 1.94, None),
        (-81.11, 1.94, (1.7725, 49.6)),  # 5
        (33.06, 5.9, None),
        (41.42, 3.55, (1.80518, 25.4)),
        (234.15, d8, None),
        (44.81, 5.85, (1.7725, 49.6)),
        (-398.69, 1.18, None),  # 10
        (INF, 0.82, None),  # 11: stop
        (56.82, 5.85, (1.8061, 40.9)),
        (-63.65, 2.88, None),
        (-27.4, 3.06, (1.84666, 23.9)),
        (559.54, 3.26, None),  # 15
        (415, 2.36, (1.618, 63.4)),
        (-47.28, 0.66, None),
        (-1900.55, 1.6, (1.834, 37.2)),
        (31.95, 1.51, None),
        (-314.71, 2.81, (1.497, 81.6)),  # 20
        (-26.03, 0.1, None),
        (187.39, 2.85, (1.48749, 70.1)),
        (-47.9, d22, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US4477153A/embodiment-1")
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
