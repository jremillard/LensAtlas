"""US7199938B2/embodiment-4: microscope objective, 14 elements, 3 mm, NA 1.48. Optiland 0.7.1.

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
    (14.1543, 3.164, 1.72825),  # 1
    (-16.9759, 5.8879, 1.603),
    (4.8977, 4.3186, None),
    (-5.361, 1.0, 1.673),
    (12.037, 4.7445, 1.603),  # 5
    (-8.2907, 0.6, None),
    (30.145, 3.1664, 1.43875),
    (-14.728, 0.2, None),
    (24.185, 1.0, 1.7725),
    (7.6815, 5.7494, 1.43875),  # 10
    (-13.606, 1.0, 1.61336),
    (-33.5309, 0.2, None),
    (8.1486, 5.4936, 1.43875),
    (-44.2904, 1.0, 1.738),
    (5.7635, 5.7745, 1.497),  # 15
    (-18.8405, 0.2, None),
    (23.2348, 1.8, 1.883),
    (-26.7849, 0.1, None),
    (2.407, 2.4611, 1.883),
    (2.3456, 0.68, 1.51633),  # 20
    (INF, 0.15, 1.51548),
    (INF, 0.17, 1.521),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US7199938B2/embodiment-4")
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
