"""US7199938B2/embodiment-1: microscope objective, 14 elements, 3 mm, NA 1.48. Optiland 0.7.1.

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
    (13.3762, 3.2178, 1.71736),  # 1
    (-14.9668, 5.1425, 1.603),
    (5.2804, 4.6044, None),
    (-5.7707, 1.0, 1.673),
    (9.5374, 4.7832, 1.603),  # 5
    (-9.2626, 0.6, None),
    (28.1567, 3.1803, 1.43875),
    (-15.5341, 0.2, None),
    (29.9163, 1.0, 1.7725),
    (7.3922, 5.7718, 1.43875),  # 10
    (-12.9696, 1.0, 1.61336),
    (-21.2722, 0.2, None),
    (8.8207, 5.4885, 1.43875),
    (-21.2676, 1.0, 1.738),
    (7.0761, 5.9531, 1.497),  # 15
    (-12.2714, 0.2, None),
    (22.0319, 1.8, 1.883),
    (-47.6732, 0.1, None),
    (2.5373, 2.4984, 1.883),
    (2.6547, 0.8, 1.51633),  # 20
    (INF, 0.15, 1.51548),
    (INF, 0.17, 1.521),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US7199938B2/embodiment-1")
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
out["fg1"] = value(build(ROWS[18:20]).paraxial.f2())
out["fg2"] = value(build(ROWS[16:18]).paraxial.f2())
out["fg3"] = value(build(ROWS[6:16]).paraxial.f2())
out["fg4"] = value(build(ROWS[3:6]).paraxial.f2())
out["fg5"] = value(build(ROWS[0:3]).paraxial.f2())
print(json.dumps(out))
