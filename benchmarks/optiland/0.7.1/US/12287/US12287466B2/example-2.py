"""US12287466B2/example-2: zoom lens, 24 elements, 49.23 to 241.24 mm, f/3.32 to 4.29. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 29

POSITIONS = {  # focal length, F-number, d13, d15, d23, d28
    1: (49.23, 3.32, 1.09, 1.2, 4.728, 70.155),
    2: (241.24, 4.29, 43.156, 0.86, 31.308, 1.849),
}


def rows(d13, d15, d23, d28):
    """Surfaces 1 to 45: radius, thickness, (index, Abbe number)."""
    return [
        (254.1882, 2.1, (1.48749, 70.24)),  # 1
        (58.2416, 1.554, None),
        (58.647, 4.7, (1.85, 23.34)),
        (96.8532, 7.324, None),
        (-164.8476, 2.001, (1.8515, 40.78)),  # 5
        (265.7294, 1.065, None),
        (286.3631, 6.353, (1.59282, 68.62)),
        (-118.2394, 12.762, None),
        (110.6701, 2.2, (1.84997, 22.51)),
        (57.9528, 9.961, (1.43875, 94.66)),  # 10
        (-1004.8879, 0.121, None),
        (69.9958, 6.855, (1.75498, 52.5)),
        (336.8474, d13, None),
        (110.1139, 2.942, (1.515, 78.97)),
        (-2770.8207, d15, None),  # 15
        (120.3378, 3.897, (1.55847, 44.04)),
        (-113.3991, 1.2, (1.9, 28.32)),
        (41.7218, 5.159, None),
        (-80.1586, 1.2, (1.47886, 87.88)),
        (121.2824, 0.12, None),  # 20
        (70.5103, 5.563, (1.82883, 23.56)),
        (-65.71, 1.211, (1.77091, 50.91)),
        (-211.9447, d23, None),
        (-77.7117, 1.01, (1.83136, 31.53)),
        (31.5682, 4.481, (1.89998, 20)),  # 25
        (442.7455, 0.45, None),
        (-497.0849, 1.001, (1.9, 31.05)),
        (155.3131, d28, None),
        (INF, 2.0, None),  # 29: stop
        (55.1754, 4.107, (1.7497, 50.67)),  # 30
        (-256.5981, 0.12, None),
        (31.6665, 9.858, (1.43896, 94.62)),
        (-31.4857, 1.201, (1.93599, 26.4)),
        (99.4938, 7.152, None),
        (386.1377, 4.399, (1.84667, 23.79)),  # 35
        (-38.7188, 6.138, None),
        (29.9145, 4.377, (1.58274, 39.73)),
        (-125.3588, 1.202, (1.92432, 34.82)),
        (19.3178, 1.038, None),
        (22.0847, 3.157, (1.59975, 38.03)),  # 40
        (63.5914, 8.77, None),
        (-20.3719, 1.201, (1.73901, 54.1)),
        (-38.8831, 5.0, None),
        (INF, 2.0, (1.51633, 64.14)),
        (INF, 30.911, None),  # 45
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US12287466B2/example-2")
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
