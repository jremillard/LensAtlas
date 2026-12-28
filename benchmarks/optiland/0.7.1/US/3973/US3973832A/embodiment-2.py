"""US3973832A/embodiment-2: camera lens, 7 elements, 1 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 1 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (0.9483, 0.08, (1.6214, 61.3)),  # 1
    (0.5452, 0.17, None),
    (1.263, 0.065, (1.6204, 60.3)),
    (0.5736, 0.4145, None),
    (0.9542, 0.31, (1.717, 47.9)),  # 5
    (-1.8101, 0.05656, None),
    (INF, 0.08354, None),  # 7: stop
    (-5.2127, 0.0767, (1.744, 44.9)),
    (-1.1791, 0.0984, None),
    (-0.6112, 0.1467, (1.7552, 27.6)),  # 10
    (1.7625, 0.0304, None),
    (-2.1584, 0.085, (1.72, 50.3)),
    (-0.5814, 0.0032, None),
    (9.2635, 0.07, (1.6214, 61.3)),
    (-1.82, 1.31, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US3973832A/embodiment-2")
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
