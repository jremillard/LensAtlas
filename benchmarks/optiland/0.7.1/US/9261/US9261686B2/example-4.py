"""US9261686B2/example-4: zoom lens, 9 elements, 28.82 to 67.9 mm, f/3.59 to 5.74. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9  # not given in the patent

POSITIONS = {  # focal length, F-number, d6, d14, d16
    1: (28.82, 3.59, 28.668, 2.99, 4.959),
    2: (44.26, 4.5, 11.704, 8.085, 8.477),
    3: (67.9, 5.74, 1.2, 14.42, 16.115),
}

ASPHERES = {  # surface: K, A4, A6, A8
    7: (0.0, -3.98377e-06, -5.79927e-08, 4.30524e-10),
    8: (0.0, 1.00321e-05, -4.12693e-08, 3.39391e-10),
    13: (0.0, 2.63642e-05, -3.31405e-07, 1.10828e-08),
    14: (0.0, 3.68743e-05, -3.76569e-07, 1.27129e-08),
    16: (0.0, 2.00869e-05, -1.53748e-07, 6.54544e-10),
}  # fmt: skip


def rows(d6, d14, d16):
    """Surfaces 1 to 20: radius, thickness, (index, Abbe number)."""
    return [
        (34.0816, 1.5, (1.8348, 42.72)),  # 1
        (18.3083, 8.527, None),
        (-130.0576, 1.0, (1.744, 44.72)),
        (47.1173, 1.619, None),
        (31.3904, 2.503, (1.9229, 20.88)),  # 5
        (57.9296, d6, None),
        (21.275, 3.573, (1.5831, 59.46)),
        (-91.5125, 3.432, None),
        (INF, 1.2, None),  # 9: stop
        (22.7124, 3.075, (1.497, 81.61)),  # 10
        (-50.8068, 0.9, (1.6398, 34.57)),
        (16.8378, 3.965, None),
        (29.9134, 2.5, (1.5831, 59.46)),
        (-58.0071, d14, None),
        (-275.9198, 0.8, (1.6935, 53.2)),  # 15
        (27.696, d16, None),
        (-41.2519, 3.12, (1.7495, 35.04)),
        (-27.9283, 30.521, None),
        (INF, 2.5, (1.5168, 64.2)),
        (INF, 1.0, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US9261686B2/example-4")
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
