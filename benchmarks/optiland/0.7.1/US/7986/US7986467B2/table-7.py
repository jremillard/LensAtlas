"""US7986467B2/table-7: zoom lens, 6 elements, 3.71 to 10.58 mm, f/2.87 to 5.51. Optiland 0.7.1.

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
    1: (3.71, 2.87, 1.1, 7.18, 3.2),
    2: (6.25, 3.82, 2.78, 3.12, 5.58),
    3: (10.58, 5.51, 1.1, 0.6, 9.78),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -4.494e-04, -6.218e-05, 9.711e-06, 0.0),
    6: (0.0, -4.511e-04, -7.505e-05, 1.61e-05, -5.048e-07),
    7: (0.0, 7.153e-04, 1.131e-05, 6.331e-06, -1.483e-06),
    9: (0.0, -3.685e-03, -1.198e-04, -3.954e-05, -5.471e-06),
    10: (0.0, 8.412e-03, -8.762e-04, 1.886e-05, 0.0),
    12: (0.0, -4.032e-03, 3.707e-04, 1.72e-03, -5.972e-04),
    13: (0.0, 2.564e-03, 0.0, 0.0, 0.0),
    14: (0.0, 1.201e-02, -3.288e-04, 3.939e-06, 7.719e-06),
}  # fmt: skip


def rows(d6, d8, d12):
    """Surfaces 1 to 16: radius, thickness, (index, Abbe number)."""
    return [
        (93.027, 0.6, (1.834, 37.3)),  # 1: stop
        (6.516, 1.29, None),
        (INF, 5.5, (1.834, 37.3)),
        (INF, 0.2, None),
        (76.069, 1.33, (1.583, 30)),  # 5
        (-8.017, d6, None),
        (-5.286, 0.5, (1.53, 55.8)),
        (-68.485, d8, None),
        (3.166, 1.71, (1.583, 59.5)),
        (-5.144, 0.4, None),  # 10
        (10.688, 1.4, (1.821, 24.1)),
        (2.232, d12, None),
        (-6.751, 1.49, (1.53, 55.8)),
        (-3.004, 1.1, None),
        (INF, 0.5, (1.517, 64.2)),  # 15
        (INF, 0.5, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7986467B2/table-7")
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
