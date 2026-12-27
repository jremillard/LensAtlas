"""US7489452B2/table-2: zoom lens, 15 elements, 61.5 to 242.51 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d6, d13, d19, d28; F/4 is assumed, no result depends on it
    1: (61.5, 4.0, 16.23, 32.04, 9.13, 65.497388),
    2: (130.0, 4.0, 49.8, 17.51, 3.9, 83.166256),
    3: (242.51, 4.0, 72.38, 4.0, 2.31, 91.828241),
}


def rows(d6, d13, d19, d28):
    """Surfaces 1 to 28: radius, thickness, (index, Abbe number)."""
    return [
        (105.463, 2.5, (1.80518, 25.4)),  # 1: stop
        (74.83, 1.94, None),
        (79.653, 9.24, (1.497, 81.6)),
        (-290.868, 1.15, None),
        (71.77, 4.3, (1.48749, 70.2)),  # 5
        (97.987, d6, None),
        (-468.378, 1.8, (1.7725, 49.6)),
        (31.082, 5.32, None),
        (-39.415, 1.85, (1.816, 46.6)),
        (64.085, 4.36, (1.84666, 23.8)),  # 10
        (-95.104, 0.54, None),
        (57.421, 2.7, (1.76182, 26.5)),
        (82.361, d13, None),
        (59.706, 6.0, (1.43875, 95)),
        (-107.075, 0.1, None),  # 15
        (106.112, 3.4, (1.72916, 54.7)),
        (-621.079, 3.0, None),
        (-50.795, 2.1, (1.84666, 23.8)),
        (-120.649, d19, None),
        (33.507, 8.36, (1.5924, 68.3)),  # 20
        (-240.009, 4.97, None),
        (324.972, 2.3, (1.7432, 49.3)),
        (31.213, 3.29, None),
        (299.989, 3.63, (1.60311, 60.7)),
        (-60.867, 0.3, None),  # 25
        (40.858, 10.84, (1.54814, 45.8)),
        (-21.791, 1.5, (1.804, 46.6)),
        (123.329, d28, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7489452B2/table-2")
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
