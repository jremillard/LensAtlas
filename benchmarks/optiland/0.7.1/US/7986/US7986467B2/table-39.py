"""US7986467B2/table-39: zoom lens, 6 elements, 4.11 to 11.72 mm, f/2.85 to 5.54. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d4, d6, d10
    1: (4.11, 2.85, 1.1, 6.63, 2.25),
    2: (6.93, 3.72, 2.75, 3.02, 4.22),
    3: (11.72, 5.54, 1.1, 0.6, 8.28),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 1.11e-03, -2.487e-06, 1.419e-07, 0.0),
    4: (0.0, 5.569e-04, 2.232e-06, 1.494e-06, -5.968e-08),
    5: (0.0, 8.231e-04, 8.251e-05, -1.808e-05, 7.477e-07),
    7: (0.0, -2.222e-03, 2.113e-04, -2.06e-05, 3.938e-05),
    8: (0.0, 1.892e-02, -2.412e-03, 7.053e-04, 0.0),
    10: (0.0, -2.014e-02, 5.164e-03, -1.905e-03, 1.342e-04),
    12: (0.0, 9.603e-03, -6.825e-04, 4.693e-05, 3.043e-06),
}  # fmt: skip


def rows(d4, d6, d10):
    """Surfaces 1 to 14: radius, thickness, (index, Abbe number)."""
    return [
        (-7.565, 6.5, (1.607, 27)),  # 1: stop
        (INF, 0.2, None),
        (10.113, 1.23, (1.607, 27)),
        (-26.073, d4, None),
        (-5.6, 0.5, (1.53, 55.8)),  # 5
        (31.04, d6, None),
        (2.929, 1.79, (1.583, 59.5)),
        (-4.572, 0.4, None),
        (10.744, 1.4, (1.821, 24.1)),
        (1.915, d10, None),  # 10
        (-12.918, 1.49, (1.53, 55.8)),
        (-3.194, 1.0, None),
        (INF, 0.5, (1.517, 64.2)),
        (INF, 0.5, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7986467B2/table-39")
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
