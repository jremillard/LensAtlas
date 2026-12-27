"""US10295807B2/example-10: zoom lens, 16 elements, 12.705 to 732.437 mm, f/3.92 to 7.8. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 21

POSITIONS = {  # focal length, F-number, d7, d13, d20
    1: (12.705, 3.92, 5.497, 192.124, 3.497),
    2: (80.231, 4.94, 106.159, 80.129, 14.83),
    3: (732.437, 7.8, 147.464, 6.472, 47.182),
}


def rows(d7, d13, d20):
    """Surfaces 1 to 30: radius, thickness, (index, Abbe number)."""
    return [
        (200.70404, 2.52, (1.5168, 64.2)),  # 1
        (96.4083, 17.892, (1.497, 81.54)),
        (-363.13872, 0.117, None),
        (128.03255, 12.263, (1.497, 81.54)),
        (-1482.97512, 4.084, None),  # 5
        (-742.62325, 4.0, (1.762, 40.1)),
        (253.89024, d7, None),
        (73.32512, 5.0, (1.95375, 32.32)),
        (19.79985, 8.02, (1.90366, 31.31)),
        (31.04454, 5.129, None),  # 10
        (-44.0018, 1.02, (1.881, 40.14)),
        (20.00014, 5.207, (1.92286, 20.88)),
        (121.71146, d13, None),
        (-309.58271, 2.422, (1.497, 81.54)),
        (-54.76137, 2.444, None),  # 15
        (366.48003, 2.259, (1.497, 81.54)),
        (-92.63774, 3.057, None),
        (47.74722, 1.5, (1.62588, 35.7)),
        (18.11373, 4.728, (1.618, 63.33)),
        (514.97999, d20, None),  # 20
        (INF, 3.725, None),  # 21: stop
        (-51.82775, 1.385, (1.883, 40.8)),
        (77.9968, 3.857, None),
        (20.13447, 6.0, (1.6398, 34.47)),
        (41.31384, 17.958, None),  # 25
        (118.21005, 0.9, (1.8515, 40.78)),
        (10.34443, 5.01, (1.59551, 39.24)),
        (-39.13153, 20.0, None),
        (INF, 1.5, (1.5168, 64.2)),
        (INF, 9.032, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US10295807B2/example-10")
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
