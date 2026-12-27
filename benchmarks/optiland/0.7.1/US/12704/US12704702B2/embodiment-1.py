"""US12704702B2/embodiment-1: zoom lens, 24 elements, 185 to 582 mm, f/5.15 to 6.48. Optiland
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

POSITIONS = {  # focal length, F-number, d5, d8, d13, d27, d32, d35, d39
    1: (185.0, 5.15, 1.8, 6.17, 90.07, 2.96, 6.34, 4.53, 18.62),
    2: (300.0, 5.7, 16.7, 13.42, 51.71, 2.31, 7.47, 4.07, 34.82),
    3: (582.0, 6.48, 39.92, 13.57, 1.4, 1.7, 2.1, 11.28, 60.52),
}


def rows(d5, d8, d13, d27, d32, d35, d39):
    """Surfaces 1 to 43: radius, thickness, (index, Abbe number)."""
    return [
        (170.806, 11.52, (1.48749, 70.2)),  # 1
        (-394.114, 29.08, None),
        (157.819, 10.8, (1.43387, 95.1)),
        (-223.673, 2.0, (1.72047, 34.7)),
        (805.986, d5, None),  # 5
        (110.937, 4.8, (1.64769, 33.8)),
        (217.526, 1.8, (1.72916, 54.7)),
        (86.185, d8, None),
        (957.252, 1.65, (1.72916, 54.7)),
        (158.741, 4.75, None),  # 10
        (-101.332, 1.65, (1.6968, 55.5)),
        (117.664, 3.18, (1.84666, 23.8)),
        (640.828, d13, None),
        (78.13, 7.53, (1.497, 81.5)),
        (-203.211, 0.15, None),  # 15
        (68.586, 5.52, (1.497, 81.5)),
        (532.441, 0.2, None),
        (58.838, 7.09, (1.497, 81.5)),
        (-222.977, 1.5, (1.8515, 40.8)),
        (97.389, 4.86, None),  # 20
        (INF, 18.11, None),  # 21: stop
        (76.887, 5.9, (1.85478, 24.8)),
        (-41.187, 1.4, (2.001, 29.1)),
        (31.126, 4.09, None),
        (47.159, 1.4, (2.00069, 25.5)),  # 25
        (29.597, 4.95, (1.65412, 39.7)),
        (-378.885, d27, None),
        (35.744, 6.15, (1.56732, 42.8)),
        (-49.358, 0.2, None),
        (-116.989, 1.2, (1.804, 46.5)),  # 30
        (36.862, 3.16, (1.58144, 40.8)),
        (-1748.879, d32, None),
        (306.743, 1.83, (1.6228, 57)),
        (-98.774, 1.2, (1.497, 81.5)),
        (28.966, d35, None),  # 35
        (-496.398, 2.02, (1.66565, 35.6)),
        (-46.067, 3.87, None),
        (-36.886, 1.3, (1.713, 53.9)),
        (56.282, d39, None),
        (-448.749, 4.64, (1.65412, 39.7)),  # 40
        (-64.608, 37.9, None),
        (INF, 1.3, (1.51633, 64.1)),
        (INF, 0.8, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US12704702B2/embodiment-1")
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
    # From surface 41, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[40:-1])
    )
print(json.dumps(out))
