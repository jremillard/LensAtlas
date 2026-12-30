"""Camera lens, 10 elements, 100 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (171.03, 41.09, 1.5168),  # 1
    (179.92, 30.0, None),
    (168.11, 9.85, 1.6204),
    (69.13, 31.19, None),
    (4993.76, 16.6, 1.671),  # 5
    (-367.63, 0.99, None),
    (86.66, 8.1, 1.6204),
    (43.8, 36.46, None),
    (273.25, 19.38, 1.67),
    (-42.88, 20.0, 1.5657),  # 10
    (-239.36, 18.21, None),
    (554.91, 19.43, 1.6204),
    (-86.13, 8.39, 1.7618),
    (179.69, 10.64, None),
    (-192.35, 9.65, 1.708),  # 15
    (-83.54, 0.69, None),
    (1973.94, 13.0, 1.6214),
    (-124.53, 150.587048, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4346966A/embodiment-1")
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


def focal_length(lens):
    return value(lens.paraxial.f2())


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
