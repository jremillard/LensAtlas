"""US12607826B2/example-2: wide-angle lens, 11 elements, 5.23 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 5.23 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (30.662, 1.75, (2.001, 29.1)),  # 1
    (10.632, 6.34, None),
    (15.903, 0.95, (1.95375, 32.3)),
    (10.31, 7.56, None),
    (-14.405, 0.95, (1.883, 40.8)),  # 5
    (63.419, 1.71, None),
    (-684.604, 3.97, (2.00069, 25.5)),
    (-17.774, 6.9, None),
    (INF, 13.0, (1.804, 46.6)),
    (INF, 3.0, None),  # 10
    (INF, 0.5, None),  # 11: stop
    (54.465, 0.7, (1.90043, 37.4)),
    (16.308, 3.8, (1.54072, 47.2)),
    (-18.168, 0.25, None),
    (INF, 12.0, (1.804, 46.6)),  # 15
    (INF, 1.5, None),
    (12.316, 3.7, (1.43875, 94.7)),
    (-14.278, 0.2, None),
    (-14.474, 0.85, (1.83481, 42.7)),
    (-52.284, 2.5, (1.497, 81.5)),  # 20
    (-24.541, 2.23, None),
    (30.55, 0.75, (1.90043, 37.4)),
    (8.684, 6.5, (1.497, 81.5)),
    (-29.335, 13.8, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12607826B2/example-2")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    lens.surfaces.add(
        index=i,
        radius=radius,
        thickness=thickness,
        material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
        is_stop=i == STOP,
    )
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("EPD", EPD)
lens.fields.set_type("angle")
lens.fields.add(y=0)
lens.wavelengths.add(WAVELENGTH, is_primary=True)


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {"f": value(lens.paraxial.f2())}
out["bf"] = paraxial_focus(lens)
print(json.dumps(out))
