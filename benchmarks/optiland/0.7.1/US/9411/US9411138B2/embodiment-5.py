"""US9411138B2/embodiment-5: zoom lens, 20 elements, 51.499 to 145.442 mm, f/2.88 to 2.9. Optiland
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

POSITIONS = {  # focal length, F-number, d5, d11, d13, d18, d23
    1: (51.499, 2.88, 2.0, 7.333526, 17.87887, 23.610714, 15.187889),
    2: (76.273, 2.89, 17.493831, 6.830669, 14.032617, 12.334585, 15.319298),
    3: (145.442, 2.9, 32.987661, 12.843617, 3.670559, 1.124376, 15.384787),
}


def rows(d5, d11, d13, d18, d23):
    """Surfaces 1 to 36: radius, thickness, (index, Abbe number)."""
    return [
        (99.29, 1.8, (1.80518, 25.46)),  # 1
        (51.806, 8.5, (1.497, 81.61)),
        (1000.0, 0.1, None),
        (61.882, 7.23, (1.618, 63.39)),
        (INF, d5, None),  # 5
        (-1000.0, 4.06, (1.90366, 31.31)),
        (-43.708, 1.5, (1.7433, 49.22)),
        (53.017, 2.446, None),
        (-113.796, 1.3, (1.7725, 49.62)),
        (23.696, 5.0, (1.84666, 23.78)),  # 10
        (141.786, d11, None),
        (-40.0, 1.0, (1.6968, 55.46)),
        (114.513, d13, None),
        (INF, 3.0, (1.7725, 49.62)),
        (-62.941, 0.1, None),  # 15
        (64.631, 6.02, (1.58913, 61.25)),
        (-36.408, 1.3, (1.84666, 23.78)),
        (-196.199, d18, None),
        (INF, 2.0, None),  # 19: stop
        (44.428, 4.78, (1.497, 81.61)),  # 20
        (-113.06, 0.1, None),
        (35.352, 3.5, (1.7725, 49.62)),
        (40.79, d23, None),
        (-140.85, 2.7, (1.84666, 23.78)),
        (-28.045, 0.8, (1.72342, 37.99)),  # 25
        (28.045, 3.027, None),
        (51.806, 3.29, (1.76182, 26.61)),
        (INF, 0.1, None),
        (82.335, 5.8, (1.497, 81.61)),
        (-20.505, 1.0, (1.84666, 23.78)),  # 30
        (INF, 2.021, None),
        (58.168, 4.2, (1.84666, 23.78)),
        (-58.168, 1.2, (1.744, 44.9)),
        (248.572, 30.115, None),
        (INF, 2.0, (1.5168, 64.2)),  # 35
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US9411138B2/embodiment-5")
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
