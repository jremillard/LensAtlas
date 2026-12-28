"""US12607826B2/example-1: wide-angle lens, 11 elements, 4.77 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 4.77 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (28.343, 1.75, (2.001, 29.1)),  # 1
    (9.613, 8.11, None),
    (18.666, 0.95, (1.95375, 32.3)),
    (10.629, 7.18, None),
    (-12.328, 0.95, (1.883, 40.8)),  # 5
    (41.971, 1.81, None),
    (-92.352, 3.5, (2.00069, 25.5)),
    (-15.446, 1.0, None),
    (INF, 13.0, (1.883, 40.8)),
    (INF, 3.0, None),  # 10
    (INF, 0.5, None),  # 11: stop
    (23.042, 0.7, (1.90043, 37.4)),
    (12.054, 3.8, (1.54072, 47.2)),
    (-17.283, 0.25, None),
    (INF, 12.0, (1.883, 40.8)),  # 15
    (INF, 3.1, None),
    (10.0, 3.59, (1.43875, 94.7)),
    (-12.548, 0.2, None),
    (-13.486, 0.85, (1.83481, 42.7)),
    (10.509, 4.12, (1.497, 81.5)),  # 20
    (-18.811, 0.3, None),
    (26.6, 0.75, (1.90043, 37.4)),
    (10.3, 5.33, (1.497, 81.5)),
    (-24.585, 13.51, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12607826B2/example-1")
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
