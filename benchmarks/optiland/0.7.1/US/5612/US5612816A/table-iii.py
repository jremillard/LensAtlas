"""Rod-shaped stereo attachment for a surgical microscope, 45 degrees, 6x. Optiland 0.7.1.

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
    (-35.277, 0.0, None),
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
    (21.288, 2.0, 1.61772),
    (-147.49, 0.0, None),
    (12.68, 3.0, 1.61772),  # 25
    (-15.399, 1.0, 1.7847),
    (-258.52, 0.0, None),
    (INF, 19.79, 1.72825),
    (INF, 1.4, None),
    (-5.233, 2.0, 1.72825),  # 30
    (-3.7584, 1.0, 1.56384),
    (-76.076, 1.6, None),
    (-4.5973, 1.4, 1.5168),
    (-13.626, 45.2, None),  # 34
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5612816A/table-iii")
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
