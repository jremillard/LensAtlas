"""Camera lens, 7 elements, 25.76 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.365  # um
STOP = 2
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (24.9171, 9.9358, 1.47454),  # 1
    (11.4855, 26.4008, None),
    (320.9305, 3.567, 1.44491),
    (-19.9207, 0.1001, None),
    (13.9293, 6.6087, 1.44491),  # 5
    (-13.21, 0.0, None),
    (-13.21, 1.0131, 1.47454),
    (9.6419, 1.0061, None),
    (9.8346, 6.3403, 1.44491),
    (-14.415, 1.0033, None),  # 10
    (-11.8551, 1.0006, 1.47454),
    (9.5828, 1.0031, None),
    (11.6447, 3.8428, 1.44491),
    (-7240.6751, 2.0, None),
    (INF, 2.55, 1.47454),  # 15
    (INF, 11.589918, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US5914823A/embodiment-1-lens-table-3")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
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


def focal_length(lens):
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["f_g1"] = focal_length(build(ROWS[0:4]))
out["f_g2"] = focal_length(build(ROWS[4:10]))
out["f_g3"] = focal_length(build(ROWS[10:14]))
out["f_e3"] = focal_length(build(ROWS[4:6]))
out["f_e4"] = focal_length(build(ROWS[6:8]))
out["f_e5"] = focal_length(build(ROWS[8:10]))
print(json.dumps(out))
