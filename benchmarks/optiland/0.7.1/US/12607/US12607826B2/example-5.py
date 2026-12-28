"""US12607826B2/example-5: wide-angle lens, 11 elements, 5.52 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 5.52 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (26.206, 1.75, (2.001, 29.1)),  # 1
    (9.259, 5.0, None),
    (12.311, 0.95, (2.001, 29.1)),
    (9.324, 6.64, None),
    (-14.733, 0.95, (1.95375, 32.3)),  # 5
    (33.722, 1.95, None),
    (137.773, 3.88, (1.8081, 22.8)),
    (-15.142, 1.0, None),
    (INF, 13.0, (1.804, 46.6)),
    (INF, 4.75, None),  # 10
    (INF, 0.5, None),  # 11: stop
    (41.415, 0.7, (1.90043, 37.4)),
    (13.82, 3.8, (1.54072, 47.2)),
    (-16.28, 1.0, None),
    (INF, 12.0, (1.804, 46.6)),  # 15
    (INF, 1.5, None),
    (14.453, 3.9, (1.43875, 94.7)),
    (-15.731, 0.2, None),
    (-16.263, 0.85, (1.83481, 42.7)),
    (49.982, 3.7, (1.497, 81.5)),  # 20
    (-18.284, 1.36, None),
    (23.655, 0.75, (1.90043, 37.4)),
    (9.552, 6.35, (1.497, 81.5)),
    (-42.522, 14.83, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12607826B2/example-5")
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
