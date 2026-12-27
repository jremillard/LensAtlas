"""US7986467B2/table-13: zoom lens, 6 elements, 3.71 to 10.57 mm, f/2.88 to 5.59. Optiland 0.7.1.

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
    1: (3.71, 2.88, 1.1, 8.33, 1.96),
    2: (6.26, 3.94, 3.07, 3.31, 5.0),
    3: (10.57, 5.59, 1.1, 0.6, 9.69),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, 2.84e-04, -1.004e-04, 1.845e-05, 0.0),
    6: (0.0, 7.315e-05, -1.199e-04, 2.429e-05, -2.329e-07),
    7: (0.0, 4.25e-04, -1.722e-04, 4.469e-05, -4.138e-06),
    9: (0.0, -2.521e-03, -1.977e-04, 2.599e-05, -3.605e-05),
    10: (0.0, 1.596e-02, -2.265e-03, 2.361e-05, 0.0),
    12: (0.0, -4.853e-03, 3.677e-04, 4.41e-03, -1.352e-03),
    14: (0.0, 5.343e-03, -3.445e-04, 3.5076e-05, -9.083e-07),
}  # fmt: skip


def rows(d6, d8, d12):
    """Surfaces 1 to 16: radius, thickness, (index, Abbe number)."""
    return [
        (-40.154, 0.6, (1.834, 37.3)),  # 1: stop
        (8.5, 1.14, None),
        (INF, 5.5, (1.834, 37.3)),
        (INF, 0.2, None),
        (43.204, 1.33, (1.583, 30)),  # 5
        (-11.849, d6, None),
        (-10.611, 0.5, (1.53, 55.8)),
        (114.179, d8, None),
        (2.916, 1.92, (1.694, 53.2)),
        (-4.459, 0.2, None),  # 10
        (-25.391, 1.4, (2.082, 30.1)),
        (2.638, d12, None),
        (-21.257, 1.65, (1.53, 55.8)),
        (-3.915, 2.18, None),
        (INF, 0.5, (1.517, 64.2)),  # 15
        (INF, 0.5, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7986467B2/table-13")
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
