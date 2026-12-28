"""US20170090163A1/table-1: zoom lens, 23 elements, 51.52 to 135.96 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 21

POSITIONS = {  # focal length, F-number, d7, d15, d20
    1: (51.52, 2.88, 1.39, 14.3, 27.99),
    2: (83.69, 2.89, 19.54, 9.95, 14.19),
    3: (135.96, 2.88, 31.16, 2.69, 9.82),
}


def rows(d7, d15, d20):
    """Surfaces 1 to 42: radius, thickness, (index, Abbe number)."""
    return [
        (314.4308, 2.29, (1.801, 34.97)),  # 1
        (80.863, 7.4, (1.497, 81.54)),
        (-411.8253, 0.2, None),
        (70.8095, 7.1, (1.43875, 94.94)),
        (INF, 0.2, None),  # 5
        (69.9388, 5.24, (1.497, 81.54)),
        (243.2625, d7, None),
        (97.335, 6.28, (1.72047, 34.71)),
        (-44.443, 1.54, (1.6223, 53.17)),
        (24.5106, 5.6, None),  # 10
        (-67.3261, 1.41, (1.497, 81.54)),
        (26.821, 4.0, (1.84661, 23.88)),
        (128.9145, 3.13, None),
        (-31.5621, 1.2, (1.91082, 35.25)),
        (268.8915, d15, None),  # 15
        (-454.7411, 2.85, (1.801, 34.97)),
        (-44.3534, 0.1, None),
        (73.4584, 4.26, (1.618, 63.33)),
        (-43.207, 1.17, (1.80518, 25.42)),
        (INF, d20, None),  # 20
        (INF, 1.3, None),  # 21: stop
        (27.8674, 7.05, (1.497, 81.54)),
        (-58.7589, 0.15, None),
        (34.5685, 2.57, (1.65412, 39.68)),
        (84.5573, 1.8, None),  # 25
        (-50.7158, 1.1, (1.90366, 31.31)),
        (23.983, 5.21, (1.497, 81.54)),
        (-62.4364, 2.8, None),
        (452.2104, 3.76, (1.80518, 25.42)),
        (-23.371, 0.96, (1.58913, 61.13)),  # 30
        (39.4316, 2.48, None),
        (-40.896, 1.0, (1.801, 34.97)),
        (60.144, 3.97, None),
        (53.07, 5.36, (1.8, 29.84)),
        (-37.6531, 4.95, None),  # 35
        (49.5305, 6.46, (1.48749, 70.24)),
        (-26.093, 1.31, (1.80518, 25.42)),
        (-92.8937, 4.4, None),
        (-27.4751, 1.26, (1.91082, 35.25)),
        (-40.9228, 26.4281, None),  # 40
        (INF, 2.85, (1.5168, 64.2)),
        (INF, 1.1, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US20170090163A1/table-1")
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
    lens = build(rows(*spaces), focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
print(json.dumps(out))
