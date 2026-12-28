"""US12050364B2/example-3: wide-angle lens, 10 elements, 3.21 mm, f/2.91. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 3.21 / 2.91

ROWS = [  # radius, thickness, (index, Abbe number)
    (31.436, 1.9, (2.00069, 25.5)),  # 1
    (12.088, 12.33, None),
    (-49.357, 1.05, (2.001, 29.1)),
    (32.411, 3.0, None),
    (-112.521, 0.85, (2.001, 29.1)),  # 5
    (35.545, 14.4, None),
    (-202.852, 3.9, (2.001, 29.1)),
    (-32.408, 13.54, None),
    (INF, 11.62, (1.8515, 40.8)),
    (INF, 4.23, None),  # 10
    (INF, 4.8, None),  # 11: stop
    (65.452, 0.5, (1.71999, 50.2)),
    (8.044, 2.9, (1.5927, 35.3)),
    (-87.265, 0.15, None),
    (INF, 11.62, (1.8515, 40.8)),  # 15
    (INF, 0.5, None),
    (17.805, 1.91, (1.48749, 70.2)),
    (-43.242, 4.87, None),
    (14.578, 2.82, (1.497, 81.6)),
    (-35.244, 0.78, None),  # 20
    (-736.379, 0.75, (2.00069, 25.5)),
    (7.315, 5.03, (1.497, 81.6)),
    (-19.079, 13.21, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12050364B2/example-3")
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
