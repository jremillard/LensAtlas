"""US7872808B2/embodiment-7: zoom lens, 6 elements, 5 to 29.5 mm, f/2.62 to 5.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8

POSITIONS = {  # focal length, F-number, d3, d7, d12, d14
    1: (5.0, 2.62, 1.56, 22.1, 8.09, 1.620407),
    2: (12.07, 3.42, 12.04, 9.57, 11.56, 1.620373),
    3: (29.5, 5.8, 12.71, 1.87, 21.75, 1.615197),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (20.553, -2.2195e-06, 6.34133e-09, -1.08278e-09, 2.44925e-12),
    4: (-17.1421, -3.19288e-04, 4.027e-06, -1.65249e-08, -5.50482e-11),
    5: (-0.960144, -4.32507e-04, 2.41405e-05, -4.52161e-07, 1.4133e-09),
    6: (-0.874539, -1.42379e-04, 6.94853e-06, 1.71842e-08, 0.0),
    7: (1.63677, -4.10464e-04, 6.07671e-06, 2.90225e-08, 6.97009e-10),
    9: (-0.177231, 8.18911e-05, -6.95549e-06, 1.18829e-06, -1.59233e-07),
    12: (1.34892, 2.21595e-03, 3.26756e-04, -3.58921e-05, 9.31966e-06),
}  # fmt: skip


def rows(d3, d7, d12, d14):
    """Surfaces 1 to 14: radius, thickness, (index, Abbe number)."""
    return [
        (33.84, 2.92, (1.8352, 53)),  # 1
        (-242.802, 0.05, (1.62524, 25.2)),
        (58.806, d3, None),
        (17.056, 0.8, (1.975, 39.5)),
        (4.508, 2.33, None),  # 5
        (10.73, 1.93, (2.2326, 16.9)),
        (16.666, d7, None),
        (INF, -1.1, None),  # 8: stop
        (4.036, 2.84, (1.56907, 71.3)),
        (-21.96, 0.1, None),  # 10
        (16.48, 0.5, (1.82114, 24.1)),
        (5.888, d12, None),
        (INF, 1.0, (1.51633, 64.1)),
        (INF, d14, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7872808B2/embodiment-7")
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
