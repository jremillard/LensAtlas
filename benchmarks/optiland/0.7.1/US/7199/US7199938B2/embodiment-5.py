"""US7199938B2/embodiment-5: microscope objective, 15 elements, 3 mm, NA 1.48. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 8.88

ROWS = [  # radius, thickness, index
    (37.0389, 2.0, 1.71736),  # 1
    (-68.0322, 0.2, None),
    (32.7452, 1.8273, 1.76182),
    (-18.2004, 5.1244, 1.603),
    (5.3141, 3.4411, None),  # 5
    (-4.8256, 1.0, 1.673),
    (12.4876, 4.4483, 1.603),
    (-8.7883, 0.6, None),
    (57.8878, 3.778, 1.43875),
    (-13.0557, 0.2, None),  # 10
    (24.4287, 1.0, 1.7725),
    (7.745, 6.3342, 1.43875),
    (-14.1749, 1.0, 1.61336),
    (-17.1629, 0.2, None),
    (9.0082, 5.5975, 1.43875),  # 15
    (-21.9651, 1.0, 1.738),
    (7.0662, 5.8105, 1.497),
    (-15.9174, 0.2, None),
    (47.1096, 1.8, 1.883),
    (-21.7926, 0.1, None),  # 20
    (2.6944, 2.5787, 1.883),
    (3.5871, 0.8, 1.51633),
    (INF, 0.15, 1.51548),
    (INF, 0.17, 1.521),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US7199938B2/embodiment-5")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(rows, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(rows)),
        )
    lens.surfaces.add(index=len(rows) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def paraxial_focus(lens):
    """From the last surface before the image plane."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


lens = build(ROWS)
out = {}
out["f"] = value(lens.paraxial.f2())
out["bf"] = paraxial_focus(lens)
out["fg1"] = value(build(ROWS[20:22]).paraxial.f2())
out["fg2"] = value(build(ROWS[18:20]).paraxial.f2())
out["fg3"] = value(build(ROWS[8:18]).paraxial.f2())
out["fg4"] = value(build(ROWS[5:8]).paraxial.f2())
out["fg5"] = value(build(ROWS[0:5]).paraxial.f2())
print(json.dumps(out))
