"""Camera lens, 8 elements, 94 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d12
    1: (INF, 1.2),
    2: (4775.31, 3.23),
    3: (564.89, 20.62),
}


def rows(d12):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (74.416, 6.44, 1.72916),  # 1
        (462.635, 0.2, None),
        (43.202, 13.21, 1.618),
        (207.495, 4.13, None),
        (1306.596, 10.99, 1.71736),  # 5
        (24.659, 6.52, None),
        (INF, 5.21, None),
        (-38.253, 2.2, 1.56732),
        (34.357, 7.71, 1.6779),
        (-65.96, 0.42, None),  # 10
        (152.37, 4.46, 1.8061),
        (-98.173, d12, None),
        (71.77, 2.4, 1.6668),
        (45.912, 6.49, None),
        (71.293, 3.78, 1.54814),  # 15
        (356.017, 39.63, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6549343B2/embodiment-5")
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
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
print(json.dumps(out))
