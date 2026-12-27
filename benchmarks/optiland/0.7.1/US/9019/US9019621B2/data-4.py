"""US9019621B2/data-4: zoom lens, 10 elements, 0.94 to 1.21 mm, f/5.41 to 5.35. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, d4, d6, d11, d15, d24
    1: (0.94, 5.41, 0.53, 0.4, 0.15, 1.72, -0.073113),
    2: (1.09, 5.56, 0.53, 0.4, 0.9, 0.98, -0.286823),
    3: (1.23, 5.4, 0.53, 0.4, 1.72, 0.16, -0.630184),
    4: (1.21, 5.35, 0.58, 0.35, 1.72, 0.16, -0.670811),
}


def rows(d4, d6, d11, d15, d24):
    """Surfaces 1 to 24: radius, thickness, (index, Abbe number)."""
    return [
        (INF, 0.36, (1.883, 40.76)),  # 1
        (1.088, 0.82, None),
        (INF, 0.31, (1.514, 74)),
        (INF, d4, None),
        (-3.668, 0.6, (1.51742, 52.43)),  # 5
        (-1.774, d6, None),
        (-1.496, 1.0, (1.51633, 64.14)),
        (-2.261, 0.25, None),
        (8.267, 0.9, (1.7725, 49.6)),
        (-2.222, 0.31, (1.92286, 18.9)),  # 10
        (-3.851, d11, None),
        (INF, 0.03, None),  # 12: stop
        (INF, 0.28, (1.48749, 70.23)),
        (1.1, 0.32, (1.5927, 35.31)),
        (1.755, d15, None),  # 15
        (2.669, 1.45, (1.48749, 70.23)),
        (-17.036, 0.16, None),
        (2.312, 1.47, (1.48749, 70.23)),
        (-2.147, 0.4, (1.92286, 18.9)),
        (-9.061, 0.17, None),  # 20
        (INF, 0.4, (1.523, 58.5)),
        (INF, 0.5, None),
        (INF, 1.6, (1.51633, 64.14)),
        (INF, d24, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US9019621B2/data-4")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == STOP,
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
