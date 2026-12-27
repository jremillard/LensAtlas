"""US9019621B2/data-2: zoom lens, 10 elements, 0.95 to 1.28 mm, f/5.1 to 5.22. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, d6, d8, d11, d15, d24
    1: (0.95, 5.1, 0.6, 0.5, 0.15, 1.54, -0.059359),
    2: (1.23, 5.48, 0.6, 0.5, 1.11, 0.58, -0.396665),
    3: (1.33, 5.4, 0.6, 0.5, 1.51, 0.18, -0.63411),
    4: (1.28, 5.22, 0.69, 0.41, 1.51, 0.18, -0.787094),
}


def rows(d6, d8, d11, d15, d24):
    """Surfaces 1 to 24: radius, thickness, (index, Abbe number)."""
    return [
        (INF, 0.36, (1.883, 40.76)),  # 1
        (1.077, 0.82, None),
        (INF, 0.31, (1.514, 74)),
        (INF, 0.28, None),
        (8.349, 0.6, (1.51742, 52.43)),  # 5
        (3.733, d6, None),
        (-10.468, 1.0, (1.51633, 64.14)),
        (-1.987, d8, None),
        (6.23, 0.9, (1.7725, 49.6)),
        (-2.754, 0.31, (1.92286, 18.9)),  # 10
        (-6.114, d11, None),
        (INF, 0.03, None),  # 12: stop
        (INF, 0.28, (1.48749, 70.23)),
        (0.733, 0.32, (1.5927, 35.31)),
        (1.228, d15, None),  # 15
        (2.477, 1.45, (1.48749, 70.23)),
        (-8.708, 0.16, None),
        (2.204, 1.47, (1.48749, 70.23)),
        (-1.833, 0.4, (1.92286, 18.9)),
        (-6.842, 0.15, None),  # 20
        (INF, 0.4, (1.523, 58.5)),
        (INF, 0.5, None),
        (INF, 1.6, (1.51633, 64.14)),
        (INF, d24, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US9019621B2/data-2")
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
