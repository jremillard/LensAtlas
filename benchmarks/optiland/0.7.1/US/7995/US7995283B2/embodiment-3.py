"""US7995283B2/embodiment-3: projection lens, 14 elements, 20 to 24 mm, f/4.03 to 4.39. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, d7, d14, d21, d27
    1: (20, 4.03, 9.9, 7.17, 1.82, 52.82),
    2: (22, 4.21, 7.01, 6.12, 2.18, 56.39),
    3: (24, 4.39, 4.86, 4.66, 2.62, 59.56),
}

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    4: (-0.597928, -9.56083e-06, -5.27977e-09, -5.43339e-12, -2.31023e-14),
    27: (0.0, 1.2983e-05, 9.9841e-09, 2.65587e-11, -3.51774e-14),
}  # fmt: skip


def rows(d7, d14, d21, d27):
    """Surfaces 1 to 27: radius, thickness, (index, Abbe number)."""
    return [
        (48.323, 3.2, (1.94087, 17.4)),  # 1
        (30.415, 7.48, None),
        (55.054, 3.5, (1.58313, 59.4)),
        (17.571, 8.79, None),
        (72.184, 5.78, (1.69895, 30.1)),  # 5
        (-138.453, 1.8, (1.497, 81.5)),
        (19.237, d7, None),
        (133.204, 2.86, (1.78472, 25.7)),
        (-66.568, 1.64, None),
        (-30.338, 1.2, (1.60311, 60.6)),  # 10
        (40.136, 0.2, None),
        (24.159, 4.37, (1.56732, 42.8)),
        (-44.037, 9.14, None),
        (INF, d14, None),  # 14: stop
        (-16.186, 1.0, (1.83481, 42.7)),  # 15
        (-24.701, 0.2, None),
        (21.486, 3.42, (1.5927, 35.3)),
        (-80.316, 0.2, None),
        (89.52, 1.0, (1.834, 37.2)),
        (14.391, 8.01, (1.497, 81.5)),  # 20
        (-20.31, d21, None),
        (-16.472, 1.2, (1.834, 37.2)),
        (-188.001, 0.15, None),
        (99.654, 8.11, (1.497, 81.5)),
        (-23.654, 0.15, None),  # 25
        (-143.782, 5.0, (1.58313, 59.4)),
        (-36.236, d27, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7995283B2/embodiment-3")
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


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    lens = build(rows(*spaces), focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
print(json.dumps(out))
