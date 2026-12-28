"""US2297452A/example-1: camera lens, 6 elements, 100 mm, f/1.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 100 / 1.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (78.9, 17.76, (1.5338, 55.4)),  # 1
    (-167.68, 3.94, (1.7283, 28.3)),
    (-1183.62, 2.96, None),
    (50.8, 18.74, (1.623, 58.1)),
    (-986.34, 3.94, (1.7283, 28.3)),  # 5
    (98.64, 6.82, None),
    (INF, 6.0, None),  # 7: stop
    (INF, 5.92, (1.6073, 49.2)),
    (28.6, 12.82, None),
    (47.34, 13.32, (1.6074, 56.7)),  # 10
    (-108.5, 34.875, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2297452A/example-1")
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
