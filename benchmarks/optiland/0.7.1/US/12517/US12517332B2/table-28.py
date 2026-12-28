"""US12517332B2/table-28: wide-angle lens, 12 elements, 5.28 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 5.28 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (28.517, 1.75, (2.001, 29.1)),  # 1
    (8.89, 5.0, None),
    (13.302, 0.95, (1.95375, 32.3)),
    (9.773, 5.55, None),
    (-12.578, 0.95, (1.854, 40.4)),  # 5
    (42.227, 1.71, None),
    (-768.01, 3.59, (2.001, 29.1)),
    (-14.928, 1.0, None),
    (INF, 13.0, (1.51633, 64.1)),
    (INF, 1.5, None),  # 10
    (INF, 1.5, None),  # 11: stop
    (38.023, 0.7, (1.83481, 42.7)),
    (10.689, 3.8, (1.54072, 47.2)),
    (-13.743, 3.25, None),
    (-17.693, 3.0, (1.51633, 64.1)),  # 15
    (-26.895, 1.53, None),
    (33.783, 3.63, (1.497, 81.5)),
    (-11.38, 0.85, (1.804, 46.6)),
    (-32.6, 0.0, None),
    (39.031, 5.77, (1.497, 81.5)),  # 20
    (-17.536, 0.3, None),
    (43.756, 0.75, (1.95375, 32.3)),
    (9.595, 7.0, (1.497, 81.5)),
    (-29.11, 13.51, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12517332B2/table-28")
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
