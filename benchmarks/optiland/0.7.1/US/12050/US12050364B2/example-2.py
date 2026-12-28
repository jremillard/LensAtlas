"""US12050364B2/example-2: wide-angle lens, 10 elements, 3.2 mm, f/2.91. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 3.2 / 2.91

ROWS = [  # radius, thickness, (index, Abbe number)
    (38.234, 1.9, (2.001, 29.1)),  # 1
    (12.083, 14.92, None),
    (-52.303, 1.05, (2.001, 29.1)),
    (15.958, 3.39, None),
    (-20.211, 0.85, (1.95375, 32.3)),  # 5
    (430.947, 2.92, None),
    (251.947, 3.9, (1.76182, 26.5)),
    (-15.877, 11.47, None),
    (INF, 11.69, (1.51633, 64.1)),
    (INF, 4.58, None),  # 10
    (INF, 2.95, None),  # 11: stop
    (48.345, 0.5, (1.7725, 49.6)),
    (8.249, 4.33, (1.59551, 39.2)),
    (-31.525, 0.15, None),
    (INF, 11.69, (1.51633, 64.1)),  # 15
    (INF, 0.5, None),
    (30.953, 1.81, (1.497, 81.6)),
    (-27.246, 4.52, None),
    (13.258, 3.12, (1.497, 81.6)),
    (-18.661, 0.76, None),  # 20
    (-35.746, 0.75, (2.001, 29.1)),
    (7.125, 5.17, (1.48749, 70.2)),
    (-13.655, 13.21, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12050364B2/example-2")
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
