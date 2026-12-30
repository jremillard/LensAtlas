"""Re-imaging system between a photo lens and a television camera. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.9  # no value depends on it
DISTANCE = -2.08  # of the object

ROWS = [  # radius, thickness, index
    (-1661.828, 5.4, 1.90265),  # 1
    (-64.69, 0.1, None),
    (44.991, 5.8, 1.90265),
    (158.416, 46.342, None),
    (-265.897, 1.0, 1.51118),  # 5
    (15.822, 3.5, None),
    (-40.8, 1.0, 1.51118),
    (24.101, 3.0, 1.90265),
    (-93.381, 0.996, None),
    (INF, 76.62, 1.56883),  # 10
    (INF, 23.0, None),
    (107.999, 1.7, 1.86074),
    (29.543, 5.2, 1.67025),
    (-100.572, 3.67, None),
    (70.377, 3.0, 1.90265),  # 15
    (-138.283, 3.228, None),
    (INF, 6.5, 1.5168),
    (INF, 1.5, 1.5444),
    (INF, 33.0, 1.60342),
    (INF, 4.0, 1.50657),  # 20
    (INF, 21.486, None),  # 21
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4867549A/table-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS, distance=DISTANCE)
out["m"] = magnification(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
