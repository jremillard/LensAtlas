"""US7554748B2/embodiment-3: zoom lens, 4 elements, 4.5 to 9 mm, f/2.8 to 4.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5  # not given in the patent

POSITIONS = {  # focal length, F-number, d4, d9
    1: (4.5, 2.8, 4.79, 4.42),
    2: (6.75, 3.8, 1.6, 5.72),
    3: (9.0, 4.6, 0.0, 7.03),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 1.0378e-02, 4.78467e-05, -2.81947e-05, 0.0),
    2: (0.0, 2.64815e-03, 1.968774e-03, -5.08294e-05, 0.0),
    3: (0.0, -2.3473e-02, -4.26209e-05, 1.27839e-04, -2.91937e-06),
    4: (0.0, -1.9523e-02, 9.9286822e-07, 1.54088e-04, -1.0544439e-05),
    8: (0.0, 8.1018e-02, -1.3199e-02, 1.08983e-03, 0.0),
    9: (0.0, 8.3572e-02, -4.92438e-03, 4.38349e-03, 0.0),
}  # fmt: skip


def rows(d4, d9):
    """Surfaces 1 to 11: radius, thickness, (index, Abbe number)."""
    return [
        (-11.779, 0.4, (1.6779, 55.2)),  # 1
        (6.376, 1.13, None),
        (7.725, 0.61, (1.7552, 27.21)),
        (13.484, d4, None),
        (INF, 0.0, None),  # 5: stop
        (2.329, 1.42, (1.713, 53.83)),
        (-16.414, 0.29, None),
        (-2.381, 0.55, (1.80518, 25.36)),
        (-6.107, d9, None),
        (INF, 0.4, (1.52308, 58.57)),  # 10
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7554748B2/embodiment-3")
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


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
print(json.dumps(out))
