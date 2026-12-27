"""US10295807B2/example-7: zoom lens, 14 elements, 12.74 to 734.488 mm, f/3.9 to 7.5. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 19

POSITIONS = {  # focal length, F-number, d7, d13, d18
    1: (12.74, 3.9, 2.871, 194.778, 4.183),
    2: (80.456, 4.71, 94.551, 86.151, 21.13),
    3: (734.488, 7.5, 130.752, 3.335, 67.746),
}


def rows(d7, d13, d18):
    """Surfaces 1 to 27: radius, thickness, (index, Abbe number)."""
    return [
        (161.41564, 2.52, (1.48749, 70.24)),  # 1
        (125.68133, 15.158, (1.43875, 94.94)),
        (-319.57785, 9.708, None),
        (133.17648, 14.534, (1.497, 81.54)),
        (INF, 2.064, None),  # 5
        (-580.86386, 4.0, (1.801, 34.97)),
        (426.05938, d7, None),
        (97.93224, 2.41, (2.00069, 25.46)),
        (23.45298, 3.298, (1.94595, 17.98)),
        (33.79631, 5.553, None),  # 10
        (-36.9332, 7.0, (1.95906, 17.47)),
        (-20.44514, 1.02, (1.91082, 35.25)),
        (-236.55113, d13, None),
        (79.29405, 2.745, (1.618, 63.33)),
        (-109.22288, 0.1, None),  # 15
        (50.98889, 1.0, (1.90366, 31.31)),
        (26.1184, 3.565, (1.618, 63.33)),
        (1936.71499, d18, None),
        (INF, 5.386, None),  # 19: stop
        (-43.27393, 1.0, (1.5168, 64.2)),  # 20
        (-355.60325, 22.85, None),
        (578.08958, 2.074, (1.5168, 64.2)),
        (-37.48658, 6.336, None),
        (14.93558, 2.128, (1.83481, 42.72)),
        (11.9352, 20.0, None),  # 25
        (INF, 1.5, (1.5168, 64.2)),
        (INF, 14.505, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US10295807B2/example-7")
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
