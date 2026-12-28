"""US8456767B2/example-1: zoom lens, 6 elements, 1.72 to 1.64 mm, f/8.11 to 8.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterialE
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 7

POSITIONS = {  # focal length, F-number, object distance, d4, d6
    1: (1.72, 8.11, 18.5, 0.34, 1.04),
    2: (1.64, 8.12, 5.6, 0.98, 0.4),
}


def rows(d4, d6):
    """Surfaces 1 to 18: radius, thickness, (index at the e line, Abbe number)."""
    return [
        (INF, 0.38, (1.88815, 40.76)),  # 1
        (1.182, 0.85, None),
        (-2.465, 0.66, (1.88815, 40.76)),
        (-2.451, d4, None),
        (1.329, 0.48, (1.59143, 61.14)),  # 5
        (1.442, d6, None),
        (INF, 0.2, None),  # 7: stop
        (5.474, 0.91, (1.77621, 49.6)),
        (-5.474, 0.53, None),
        (INF, 0.31, (1.51564, 75)),  # 10
        (INF, 0.53, None),
        (4.013, 1.5, (1.48915, 70.23)),
        (-1.951, 0.39, (1.9343, 18.9)),
        (-4.38, 1.37, None),
        (INF, 0.4, (1.52498, 59.89)),  # 15
        (INF, 0.3, None),
        (INF, 1.0, (1.51825, 64.14)),
        (INF, 0.65, (1.50801, 60)),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF):
    lens = Optic("US8456767B2/example-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterialE(*glass) if glass else "air",
            is_stop=i == STOP,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


out = {}
for position, (focal, f_number, distance, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number, distance=distance)
    out[f"f_{position}"] = value(lens.paraxial.f2())
print(json.dumps(out))
