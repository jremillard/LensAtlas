"""US8879162B2/example-17: zoom lens, 7 elements, 4.52 to 17.33 mm, f/2.91 to 6.41. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5

POSITIONS = {  # focal length, F-number, d4, d10, d12
    1: (4.52, 2.91, 11.62, 2.57, 2.57),
    2: (8.62, 4.08, 5.0, 7.61, 2.19),
    3: (17.33, 6.41, 0.95, 17.07, 2.43),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 8.42149e-04, -2.17388e-05, 1.54302e-07, 0.0),
    2: (-0.61, 6.07843e-04, 5.34815e-05, 3.08827e-08, 0.0),
    3: (0.0, -1.0983e-03, 0.0, 0.0, 0.0),
    4: (0.0, -1.16616e-03, -1.57027e-05, 2.30965e-07, -2.9244e-08),
    6: (-0.509, -7.13132e-04, -9.48462e-06, -4.45919e-06, 0.0),
    7: (0.0, 5.91213e-04, -2.3397e-05, -3.72235e-06, 0.0),
    12: (0.0, 9.60394e-04, -2.39826e-05, 5.5928e-07, 1.84502e-09),
    13: (0.0, 3.00631e-04, -7.68117e-05, 2.34649e-06, 0.0),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 18: radius, thickness, (index, Abbe number)."""
    return [
        (-29.631, 0.1, (1.5311, 55.91)),  # 1
        (4.562, 1.59, None),
        (6.722, 1.45, (1.63493, 23.9)),
        (10.644, d4, None),
        (INF, 0.7, None),  # 5: stop
        (4.486, 1.43, (1.58313, 59.46)),
        (-12.734, 0.1, None),
        (6.541, 1.31, (1.58313, 59.38)),
        (-13.845, 0.4, (1.64769, 33.79)),
        (3.043, d10, None),  # 10
        (-56.052, 1.7, (1.5311, 55.91)),
        (-7.131, d12, None),
        (-20.0, 0.6, (1.5311, 55.91)),
        (-20.0, 0.35, None),
        (INF, 0.3, (1.51633, 64.14)),  # 15
        (INF, 0.5, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.37, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8879162B2/example-17")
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
