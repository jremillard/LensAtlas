"""US12607826B2/example-4: wide-angle lens, 11 elements, 5.52 mm, f/2.8. Optiland 0.7.1.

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
    (26.962, 1.75, (2.001, 29.1)),  # 1
    (10.032, 5.92, None),
    (14.571, 0.95, (1.95375, 32.3)),
    (9.653, 8.18, None),
    (-14.766, 0.95, (1.883, 40.8)),  # 5
    (28.464, 1.69, None),
    (134.987, 4.09, (2.00069, 25.5)),
    (-18.112, 1.0, None),
    (INF, 13.0, (1.804, 46.6)),
    (INF, 3.0, None),  # 10
    (INF, 0.5, None),  # 11: stop
    (36.531, 0.7, (1.90043, 37.4)),
    (13.128, 3.8, (1.54072, 47.2)),
    (-15.722, 0.25, None),
    (INF, 12.0, (1.804, 46.6)),  # 15
    (INF, 1.5, None),
    (12.789, 3.23, (1.43875, 94.7)),
    (-13.722, 0.2, None),
    (-14.62, 0.85, (1.83481, 42.7)),
    (46.52, 3.11, (1.497, 81.5)),  # 20
    (-19.985, 0.3, None),
    (30.29, 0.75, (1.90043, 37.4)),
    (9.71, 6.5, (1.497, 81.5)),
    (-28.547, 15.35, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12607826B2/example-4")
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
