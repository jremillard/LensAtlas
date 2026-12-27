"""US9411138B2/embodiment-4: zoom lens, 20 elements, 51.46 to 145.498 mm, f/2.84 to 2.9. Optiland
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

POSITIONS = {  # focal length, F-number, d5, d11, d13, d18
    1: (51.46, 2.84, 2.0, 7.48099, 17.035759, 26.300251),
    2: (76.488, 2.87, 19.210424, 6.540927, 13.495115, 13.570535),
    3: (145.498, 2.9, 36.420848, 11.82175, 3.574652, 0.99975),
}


def rows(d5, d11, d13, d18):
    """Surfaces 1 to 36: radius, thickness, (index, Abbe number)."""
    return [
        (82.909, 1.79, (1.80518, 25.46)),  # 1
        (52.181, 8.18, (1.497, 81.61)),
        (791.13, 0.1, None),
        (64.878, 6.93, (1.497, 81.61)),
        (INF, d5, None),  # 5
        (-1000.0, 4.17, (1.90366, 31.31)),
        (-41.887, 1.5, (1.7433, 49.22)),
        (48.379, 2.768, None),
        (-78.419, 1.0, (1.7725, 49.62)),
        (27.71, 4.79, (1.84666, 23.78)),  # 10
        (1000.0, d11, None),
        (-40.087, 1.0, (1.6968, 55.46)),
        (132.285, d13, None),
        (INF, 3.0, (1.7725, 49.62)),
        (-54.56, 0.1, None),  # 15
        (62.811, 5.78, (1.58913, 61.25)),
        (-40.221, 1.0, (1.84666, 23.78)),
        (-689.578, d18, None),
        (INF, 2.0, None),  # 19: stop
        (44.256, 4.78, (1.497, 81.61)),  # 20
        (-118.533, 0.1, None),
        (35.481, 3.5, (1.7725, 49.62)),
        (44.458, 15.232, None),
        (-131.44, 3.88, (1.84666, 23.78)),
        (-27.805, 0.84, (1.72342, 37.99)),  # 25
        (28.592, 4.062, None),
        (56.267, 3.29, (1.76182, 26.61)),
        (INF, 0.1, None),
        (89.591, 5.8, (1.497, 81.61)),
        (-20.179, 1.0, (1.84666, 23.78)),  # 30
        (INF, 3.688, None),
        (58.62, 4.2, (1.84666, 23.78)),
        (-58.62, 1.28, (1.7725, 49.62)),
        (496.812, 26.323, None),
        (INF, 2.0, (1.5168, 64.2)),  # 35
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US9411138B2/embodiment-4")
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
