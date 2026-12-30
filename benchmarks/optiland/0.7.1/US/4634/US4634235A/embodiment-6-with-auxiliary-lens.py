"""Camera lens, 8 elements, 35 mm, f/2.8. Optiland 0.7.1.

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
    (18.699, 7.0, 1.7725),  # 1
    (42.908, 1.4, None),
    (-144.309, 2.49, 1.72825),
    (18.009, 3.14, None),
    (47.519, 3.09, 1.834),  # 5
    (-71.59, 0.5, None),
    (22.968, 1.57, 1.8042),
    (73.435, 1.19, None),
    (-23.357, 1.09, 1.5934),
    (32.28, 0.88, None),  # 10
    (879.22, 2.66, 1.7725),
    (-20.18, 0.1, None),
    (39.623, 1.0, 1.6727),
    (23.481, 1.0, None),
    (34.982, 2.0, 1.755),  # 15
    (59.31, 20.81102, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4634235A/embodiment-6-with-auxiliary-lens")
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
