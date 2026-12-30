"""Rod-shaped stereo attachment for a surgical microscope, 60 degrees, 8x. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (28.387, 3.0, 1.60562),  # 1
    (-14.855, 1.0, 1.7847),
    (-35.227, 0.0, None),
    (INF, 48.62, 1.65113),
    (INF, 0.0, None),  # 5
    (20.833, 4.0, 1.60342),
    (-7.9433, 2.0, 1.7847),
    (-15.51, 0.0, None),
    (INF, 53.85, 1.65113),
    (INF, 0.0, None),  # 10
    (15.51, 2.0, 1.7847),
    (7.9433, 4.0, 1.60342),
    (-7.9433, 2.0, 1.7847),
    (-15.51, 0.0, None),
    (INF, 53.85, 1.65113),  # 15
    (INF, 0.0, None),
    (15.51, 2.0, 1.7847),
    (7.9433, 4.0, 1.60342),
    (-7.9433, 2.0, 1.7847),
    (-15.51, 0.0, None),  # 20
    (INF, 53.85, 1.65113),
    (INF, 0.0, None),
    (19.5208, 3.0, 1.61772),
    (-9.60378, 1.0, 1.7847),
    (-40.4719, 0.0, None),  # 25
    (11.1552, 2.0, 1.60342),
    (-250.0, 0.0, None),
    (INF, 17.11, 1.72825),
    (INF, 0.5, None),
    (-6.1514, 2.0, 1.72825),  # 30
    (-3.25855, 1.0, 1.56384),
    (69.5948, 1.0, None),
    (-3.37032, 1.0, 1.60562),
    (-11.0651, 1.0, None),
    (-3.79897, 1.5, 1.5168),  # 35
    (-8.59761, 46.0, None),  # 36
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5612816A/table-iv")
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


out = {}
lens = build(ROWS)
out["bf"] = focus(lens)
print(json.dumps(out))
