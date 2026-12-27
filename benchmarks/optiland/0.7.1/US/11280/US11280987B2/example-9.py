"""US11280987B2/example-9: zoom lens, 33 elements, 16.6 to 663.984 mm, f/2.2 to 4.09. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 45

POSITIONS = {  # focal length, F-number, d14, d16, d23, d27, d33
    1: (16.6, 2.2, 2.182, 1.822, 50.199, 182.811, 5.33),
    2: (339.462, 2.19, 19.035, 193.121, 7.427, 5.587, 17.174),
    3: (663.984, 4.09, 17.807, 208.383, 2.308, 11.627, 2.219),
}


def rows(d14, d16, d23, d27, d33):
    """Surfaces 1 to 62: radius, thickness, (index, Abbe number)."""
    return [
        (-1220.13577, 5.0, (1.80399, 46.82)),  # 1
        (358.76069, 5.0, None),
        (357.20536, 29.353, (1.43387, 95.18)),
        (-574.76469, 1.657, None),
        (393.29772, 5.0, (1.50001, 64.57)),  # 5
        (273.44988, 41.425, None),
        (414.08402, 12.733, (1.43387, 95.18)),
        (4909.52506, 0.151, None),
        (385.64581, 14.025, (1.43387, 95.18)),
        (6158305.95786, 2.127, None),  # 10
        (315.28961, 11.043, (1.49417, 80.9)),
        (924.73552, 0.12, None),
        (254.93587, 21.751, (1.43387, 95.18)),
        (-957.57613, d14, None),
        (-898.69838, 4.25, (1.73693, 44.45)),  # 15
        (-5462.62877, d16, None),
        (1079.38423, 2.0, (1.89211, 38.96)),
        (41.72948, 11.778, None),
        (-93.42198, 4.201, (1.80809, 22.76)),
        (-51.48213, 1.478, (1.75454, 52.55)),  # 20
        (318.3663, 0.201, None),
        (102.75784, 6.738, (1.80809, 22.76)),
        (-534.64079, d23, None),
        (-232.0974, 1.566, (1.48851, 81.77)),
        (57.76665, 8.696, (1.66073, 43.58)),  # 25
        (-114.26206, 4.528, (1.93298, 34.8)),
        (469.88568, d27, None),
        (-211.30512, 5.778, (1.80809, 22.76)),
        (-84.06941, 3.475, (1.59422, 64.88)),
        (827.86761, 6.873, None),  # 30
        (-68.97962, 1.749, (1.5927, 35.31)),
        (-64.44879, 1.591, (1.6956, 59.05)),
        (-430.94925, d33, None),
        (-527.27735, 7.067, (1.82879, 45.97)),
        (-96.37523, 0.716, None),  # 35
        (409.73047, 8.292, (1.59282, 68.62)),
        (-183.36916, 1.293, None),
        (198.12931, 7.748, (1.6956, 59.05)),
        (-413.94221, 7.341, None),
        (129.08702, 14.867, (1.43875, 94.66)),  # 40
        (-117.67998, 2.669, (1.89999, 20)),
        (-216.94636, 7.895, None),
        (-289.2112, 2.649, (1.99634, 28.23)),
        (822.13351, 10.822, None),
        (INF, 3.92, None),  # 45: stop
        (-199.69969, 1.0, (1.84695, 30.5)),
        (77.58579, 0.12, None),
        (67.16177, 5.642, (1.55072, 54.68)),
        (-5938.52043, 77.186, None),
        (142.16676, 8.574, (1.87394, 21.33)),  # 50
        (-145.94626, 1.137, None),
        (153.29658, 1.0, (1.89275, 35.68)),
        (39.70983, 11.793, (1.63246, 63.77)),
        (-144.9909, 1.18, None),
        (-85.30121, 9.441, (1.48749, 70.24)),  # 55
        (-39.82846, 1.88, (1.88846, 39.15)),
        (264.80405, 0.131, None),
        (154.42119, 18.143, (1.48749, 70.24)),
        (-48.72863, 0.0, None),
        (INF, 63.0, (1.60863, 46.6)),  # 60
        (INF, 8.5, (1.51633, 64.14)),
        (INF, 30.796, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US11280987B2/example-9")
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
