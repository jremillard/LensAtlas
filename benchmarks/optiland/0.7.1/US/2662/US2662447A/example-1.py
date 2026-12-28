"""US2662447A/example-1: camera lens, 8 elements, 100 mm, f/1.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10
EPD = 100 / 1.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (163.48, 3.74, (1.61959, 60.5)),  # 1
    (143.31, 1.87, None),
    (66.5, 3.44, (1.72713, 28.4)),
    (41.41, 15.74, (1.61966, 55)),
    (196.91, 0.28, None),  # 5
    (41.41, 11.79, (1.70329, 41.1)),
    (159.87, 1.55, None),
    (196.91, 3.35, (1.54826, 45.8)),
    (25.02, 11.45, None),
    (INF, 9.26, None),  # 10: stop
    (-30.09, 2.0, (1.64819, 33.7)),
    (INF, 10.31, (1.61959, 60.5)),
    (-41.41, 0.37, None),
    (288.32, 7.45, (1.69347, 53.5)),
    (-61.82, 66.602, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2662447A/example-1")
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
    return lens


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


lens = build()
out = {"f": value(lens.paraxial.f2())}
out["bf"] = paraxial_focus(lens)
print(json.dumps(out))
