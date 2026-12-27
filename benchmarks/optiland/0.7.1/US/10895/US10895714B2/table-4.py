"""US10895714B2/table-4: zoom lens, 20 elements, 72.09 to 194.61 mm, f/4.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 18

POSITIONS = {  # focal length, F-number, d7, d14, d17
    1: (72.09, 4.1, 1.94, 27.29, 13.37),
    2: (118.86, 4.1, 22.95, 17.4, 2.25),
    3: (194.61, 4.1, 35.85, 1.0, 5.75),
}


def rows(d7, d14, d17):
    """Surfaces 1 to 35: radius, thickness, (index, Abbe number)."""
    return [
        (120.851, 3.33, (1.48749, 70.23)),  # 1
        (315.461, 12.15, None),
        (95.307, 2.1, (1.66565, 35.64)),
        (49.107, 6.4, (1.497, 81.54)),
        (307.76, 0.15, None),  # 5
        (75.771, 4.96, (1.43875, 94.66)),
        (-948.148, d7, None),
        (-392.683, 1.1, (1.91082, 35.25)),
        (38.248, 4.53, None),
        (-48.536, 1.15, (1.48749, 70.23)),  # 10
        (44.085, 4.32, (1.84666, 23.78)),
        (-106.227, 0.71, None),
        (-60.502, 1.15, (1.7725, 49.6)),
        (2593.264, d14, None),
        (206.75, 5.29, (1.7725, 49.6)),  # 15
        (-31.897, 1.3, (2.001, 29.13)),
        (-67.197, d17, None),
        (INF, 0.15, None),  # 18: stop
        (30.956, 3.5, (1.804, 46.57)),
        (64.686, 3.33, None),  # 20
        (36.964, 5.7, (1.90366, 31.32)),
        (17.578, 4.95, (1.497, 81.54)),
        (78.241, 3.99, None),
        (59.13, 3.78, (1.85478, 24.8)),
        (-67.372, 1.0, (1.59551, 39.24)),  # 25
        (40.858, 2.22, None),
        (-100.615, 1.0, (1.834, 37.34)),
        (44.661, 2.37, None),
        (110.296, 2.82, (1.91082, 35.25)),
        (-88.626, 0.15, None),  # 30
        (61.598, 6.2, (1.48749, 70.23)),
        (-24.988, 1.4, (1.91082, 35.25)),
        (87.005, 8.48, None),
        (82.28, 4.73, (1.6398, 36.2)),
        (-80.687, 56.43, None),  # 35
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US10895714B2/table-4")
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
    out[f"bf_{position}"] = paraxial_focus(lens)
print(json.dumps(out))
