"""US5249079A/table-4: zoom lens, 14 elements, 35.9 to 131.5 mm, f/3.61 to 4.56. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, d5, d13, d19, d27
    1: (35.9, 3.608, 0.823, 18.996, 9.041, 53.2688),
    2: (131.5, 4.56, 27.032, 1.1, 0.728, 78.3696),
}


def rows(d5, d13, d19, d27):
    """Surfaces 1 to 27: radius, thickness, (index, Abbe number)."""
    return [
        (155.12197, 2.2, (1.80518, 25.43)),  # 1
        (51.21901, 7.1, (1.5168, 64.2)),
        (-287.11129, 0.15, None),
        (50.297, 4.5, (1.7725, 49.77)),
        (309.92376, d5, None),  # 5
        (100.68405, 1.3, (1.7545, 51.57)),
        (15.885, 4.15, None),
        (-96.119, 1.2, (1.6968, 56.47)),
        (44.324, 0.15, None),
        (24.656, 2.7, (1.84666, 23.8)),  # 10
        (347.43575, 1.6, None),
        (-30.049, 1.1, (1.618, 63.39)),
        (289.4356, d13, None),
        (INF, 1.24, None),  # 14: stop
        (88.90098, 2.4, (1.5168, 64.2)),  # 15
        (-52.114, 0.15, None),
        (35.739, 4.2, (1.54072, 47.2)),
        (-35.739, 1.2, (1.7552, 27.51)),
        (214.30806, d19, None),
        (33.161, 3.18, (1.60342, 38)),  # 20
        (240.2691, 7.47, None),
        (-85.75998, 4.55, (1.80741, 31.59)),
        (30.608, 1.94, None),
        (-196.06305, 3.0, (1.5168, 64.2)),
        (-29.783, 0.2, None),  # 25
        (38.452, 4.2, (1.51742, 52.2)),
        (-166.695, d27, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US5249079A/table-4")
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
    lens = build(rows(*spaces), focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
print(json.dumps(out))
