"""US7986467B2/table-1: zoom lens, 6 elements, 3.71 to 10.58 mm, f/2.87 to 5.48. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d6, d8, d12
    1: (3.71, 2.87, 1.1, 7.02, 3.18),
    2: (6.25, 3.83, 2.76, 2.92, 5.62),
    3: (10.58, 5.48, 1.1, 0.5, 9.7),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -4.399e-04, -6.997e-06, 1.971e-06, -5.414e-08),
    9: (0.0, -2.412e-03, 3.75e-05, -5.207e-05, 1.195e-05),
    10: (0.0, 1.191e-02, -1.353e-03, 1.823e-04, 0.0),
    12: (0.0, -8.013e-03, 1.503e-03, 1.512e-03, -5.761e-04),
    14: (0.0, 1.085e-02, -1.928e-04, -6.095e-05, 1.471e-05),
}  # fmt: skip


def rows(d6, d8, d12):
    """Surfaces 1 to 16: radius, thickness, (index, Abbe number)."""
    return [
        (24.919, 0.6, (1.834, 37.3)),  # 1: stop
        (5.222, 1.49, None),
        (INF, 5.5, (1.834, 37.3)),
        (INF, 0.2, None),
        (13.895, 1.31, (1.583, 30)),  # 5
        (-16.389, d6, None),
        (-8.395, 0.5, (1.53, 55.8)),
        (25.056, d8, None),
        (3.157, 1.7, (1.583, 59.5)),
        (-5.035, 0.4, None),  # 10
        (12.237, 1.4, (1.821, 24.1)),
        (2.324, d12, None),
        (-6.292, 1.49, (1.53, 55.8)),
        (-2.95, 1.1, None),
        (INF, 0.5, (1.517, 64.2)),  # 15
        (INF, 0.5, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7986467B2/table-1")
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
