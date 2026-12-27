"""US7502172B2/example-12: zoom lens, 6 elements, 6.56 to 25.86 mm, f/2.86 to 6.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7

POSITIONS = {  # focal length, F-number, d2, d9, d11
    1: (6.56, 2.86, 16.51, 2.49, 2.86),
    2: (12.67, 4.33, 7.34, 8.69, 2.19),
    3: (25.86, 6.9, 1.23, 18.98, 1.9),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-5.361, 2.91e-04, -3.55384e-06, -1.46834e-08, 4.48856e-10),
    2: (-54123780.008, 5.95382e-04, -5.0498e-06, -3.48145e-08, 7.20173e-10),
    3: (-0.538, 5.56671e-05, -9.97132e-06, 9.92e-07, 0.0),
    4: (-1793111.847, 2.95826e-04, 1.93546e-06, -7.03818e-08, 0.0),
    11: (-3.691, -8.73664e-04, 1.38603e-05, -2.07023e-07, 2.82176e-09),
    12: (3.531, -3.47723e-03, 1.13536e-04, 1.61584e-06, -2.0347e-08),
    13: (193.221, -3.8422e-03, 3.42955e-05, 6.55069e-06, -7.12518e-08),
}  # fmt: skip


def rows(d2, d9, d11):
    """Surfaces 1 to 17: radius, thickness, (index, Abbe number)."""
    return [
        (-9.944, 0.9, (1.497, 81.54)),  # 1
        (7401.919, d2, None),
        (6.282, 1.22, (1.8061, 40.92)),
        (-857.948, 0.1, None),
        (6.206, 1.15, (1.51633, 64.14)),  # 5
        (-5697.765, 0.1, None),
        (INF, 0.1, None),  # 7: stop
        (31.899, 1.06, (1.80518, 25.42)),
        (3.499, d9, None),
        (-438.02, 2.74, (1.52542, 55.78)),  # 10
        (-5.87, d11, None),
        (-12.016, 1.0, (1.52542, 55.78)),
        (-76.944, 0.1, None),
        (INF, 0.4, (1.54771, 62.84)),
        (INF, 0.2, None),  # 15
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.37, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7502172B2/example-12")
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
