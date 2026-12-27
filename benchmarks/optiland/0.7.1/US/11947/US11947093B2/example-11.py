"""US11947093B2/example-11: zoom lens, 25 elements, 8.523 to 317.447 mm, f/1.96 to 4.51. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 22

POSITIONS = {  # focal length, F-number, d6, d8, d18, d21, d31, d34, d44
    1: (8.523, 1.96, 0.805, 0.777, 56.004, 6.314, 1.554, 26.005, 5.336),
    2: (164.068, 2.32, 10.833, 49.506, 2.509, 1.053, 1.554, 26.005, 5.336),
    3: (16.491, 3.81, 0.805, 0.777, 56.004, 6.314, 15.819, 2.332, 14.748),
    4: (317.447, 4.51, 10.833, 49.506, 2.509, 1.053, 15.819, 2.332, 14.748),
}


def rows(d6, d8, d18, d21, d31, d34, d44):
    """Surfaces 1 to 47: radius, thickness, (index, Abbe number)."""
    return [
        (299.31032, 2.0, (1.80518, 25.42)),  # 1
        (102.2153, 3.434, None),
        (132.09799, 14.123, (1.43875, 94.94)),
        (-363.77668, 0.12, None),
        (85.2467, 16.047, (1.497, 81.54)),  # 5
        (5111.22964, d6, None),
        (65.43358, 10.189, (1.76385, 48.49)),
        (155.9378, d8, None),
        (139.8021, 0.8, (2.00069, 25.46)),
        (17.27209, 5.043, None),  # 10
        (71.76846, 0.8, (1.91082, 35.25)),
        (42.13209, 2.514, None),
        (-402.40306, 7.786, (1.95906, 17.47)),
        (-16.57833, 0.81, (1.94933, 33.01)),
        (62.12462, 0.12, None),  # 15
        (29.89038, 4.531, (1.67504, 34.21)),
        (-222.40209, 0.8, (1.97913, 20.74)),
        (225.35993, d18, None),
        (-26.34903, 2.257, (1.95906, 17.47)),
        (-16.29564, 0.81, (1.90117, 37.72)),  # 20
        (-154.89979, d21, None),
        (INF, 1.606, None),  # 22: stop
        (889.76702, 3.559, (1.7807, 49.93)),
        (-33.69194, 0.12, None),
        (45.85832, 6.038, (1.48629, 72.58)),  # 25
        (-30.44904, 0.8, (2, 24.52)),
        (-226.05612, 11.226, None),
        (110.85609, 6.667, (1.59704, 45.19)),
        (-28.09052, 0.5, None),
        (-27.26547, 0.8, (1.47332, 66.17)),  # 30
        (-86.99591, d31, None),
        (-78.10331, 0.81, (1.95812, 32.19)),
        (31.26123, 2.413, (1.98519, 15.77)),
        (57.47125, d34, None),
        (63.92529, 6.978, (1.78571, 32.65)),  # 35
        (-69.88677, 1.34, None),
        (64.14166, 7.532, (1.48749, 70.24)),
        (-44.90547, 0.8, (1.99999, 22.24)),
        (-107.50471, 3.947, None),
        (55.41716, 7.742, (1.497, 81.54)),  # 40
        (-46.27283, 0.859, (1.98198, 27.55)),
        (123.5288, 0.863, None),
        (272.2196, 2.47, (1.43202, 79.72)),
        (-100.80539, d44, None),
        (INF, 33.0, (1.60859, 46.44)),  # 45
        (INF, 13.2, (1.51633, 64.05)),
        (INF, 5.485, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US11947093B2/example-11")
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
