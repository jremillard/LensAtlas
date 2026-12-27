"""US7589910B2/embodiment-5: zoom lens, 9 elements, 5.24 to 13.1 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7

POSITIONS = {  # focal length, F-number, d6, d16, d18; F/4 is assumed, no result depends on it
    1: (5.24, 4.0, 22.434, 6.76, 0.599981),
    2: (8.13, 4.0, 10.222, 9.309, 0.599982),
    3: (13.1, 4.0, 1.816, 13.696, 0.599725),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -2.66404e-05, 2.51497e-07, -1.81549e-08, 9.02091e-11),
    8: (0.0, -8.70033e-05, 4.18211e-07, -1.17839e-07, 4.35044e-09),
    16: (0.0, 2.47518e-04, 4.61017e-06, -2.17379e-06, 1.54197e-08),
}  # fmt: skip


def rows(d6, d16, d18):
    """Surfaces 1 to 18: radius, thickness, (index, Abbe number)."""
    return [
        (26.994, 1.6, (1.7331, 48.89)),  # 1
        (9.233, 3.01, None),
        (54.196, 0.9, (1.7725, 49.6)),
        (8.75, 3.6, None),
        (16.669, 2.89, (1.71736, 29.52)),  # 5
        (250.0, d6, None),
        (INF, 1.0, None),  # 7: stop
        (8.038, 1.57, (1.79952, 42.22)),
        (35.515, 0.1, None),
        (10.515, 1.56, (1.7725, 49.6)),  # 10
        (-13.804, 0.96, (1.834, 37.16)),
        (4.277, 3.53, (1.497, 81.54)),
        (8.0, 0.25, None),
        (7.23, 0.5, (1.734, 51.47)),
        (4.239, 3.4, (1.43875, 94.94)),  # 15
        (-19.927, d16, None),
        (INF, 1.24, (1.5168, 64.2)),
        (INF, d18, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7589910B2/embodiment-5")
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
