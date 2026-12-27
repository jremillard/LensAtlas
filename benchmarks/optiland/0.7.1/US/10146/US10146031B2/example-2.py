"""US10146031B2/example-2: zoom lens, 26 elements, 12.651 to 506.058 mm, f/3.62 to 4.73. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 27

POSITIONS = {  # focal length, F-number, d8, d18, d26
    1: (12.651, 3.62, 4.387, 154.357, 2.111),
    2: (67.66, 3.62, 75.998, 69.544, 15.313),
    3: (506.058, 4.73, 107.417, 4.279, 49.16),
}


def rows(d8, d18, d26):
    """Surfaces 1 to 47: radius, thickness, (index, Abbe number)."""
    return [
        (131.82945, 5.818, (1.5168, 64.2)),  # 1
        (80.92297, 22.933, (1.497, 81.54)),
        (-563.26176, 0.93, None),
        (129.63439, 5.01, (1.72, 43.69)),
        (70.89036, 18.205, (1.497, 81.54)),  # 5
        (INF, 3.151, None),
        (-347.30926, 5.0, (1.7859, 44.2)),
        (-11808.64503, d8, None),
        (427.60196, 1.0, (1.713, 53.87)),
        (50.12136, 2.763, None),  # 10
        (225.92877, 1.01, (1.7725, 49.6)),
        (23.70911, 6.44, (1.80518, 25.42)),
        (142.32273, 2.529, None),
        (-102.18143, 2.824, (1.618, 63.33)),
        (108.97232, 5.595, None),  # 15
        (-47.21663, 2.766, (1.79952, 42.22)),
        (-29.04073, 1.21, (1.62299, 58.16)),
        (184.94702, d18, None),
        (76.11815, 3.799, (1.43875, 94.66)),
        (-71.99333, 0.1, None),  # 20
        (75.69829, 1.089, (1.91082, 35.25)),
        (36.68941, 4.382, (1.497, 81.54)),
        (-178.96354, 0.1, None),
        (54.86769, 4.254, (1.497, 81.54)),
        (-73.43279, 2.171, (1.713, 53.87)),  # 25
        (-271.64341, d26, None),
        (INF, 2.51, None),  # 27: stop
        (-50.41133, 3.983, (1.51823, 58.9)),
        (20.0126, 2.148, (1.91082, 35.25)),
        (34.23856, 8.719, None),  # 30
        (40.01928, 2.387, (1.51742, 52.43)),
        (22.70464, 1.976, None),
        (32.54405, 2.945, (1.64769, 33.79)),
        (-65.00724, 2.576, None),
        (-94.60046, 1.398, (2.001, 29.13)),  # 35
        (42.46595, 19.852, None),
        (190.17379, 2.134, (1.69895, 30.13)),
        (-76.19387, 6.94, None),
        (130.15933, 2.313, (1.59522, 67.73)),
        (-59.00926, 0.418, None),  # 40
        (34.86461, 1.975, (1.804, 46.58)),
        (18.10286, 4.501, (1.497, 81.54)),
        (-44.40582, 0.203, None),
        (-49.10061, 2.637, (1.91082, 35.25)),
        (-9535.08815, 20.0, None),  # 45
        (INF, 1.5, (1.5168, 64.2)),
        (INF, 7.279, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US10146031B2/example-2")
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


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    # From surface 45, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[44:-1])
    )
print(json.dumps(out))
