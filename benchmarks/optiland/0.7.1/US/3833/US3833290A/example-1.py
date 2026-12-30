"""Camera lens, 9 elements, 1 mm, f/3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (1.1, 0.035, 1.7),  # 1
    (0.47, 0.26, None),
    (0.72, 0.2, 1.85),
    (1.1, 0.0508, None),
    (0.98, 0.215, 1.8),  # 5
    (0.47, 0.05, None),
    (0.61, 0.153, 1.71),
    (-0.4, 0.08, 1.6),
    (2.4, 0.07, None),
    (2.4, 0.04, 1.46),  # 10
    (0.51, 0.48, 1.69),
    (-0.3645, 0.0052, None),
    (-0.36, 0.0504, 1.85),
    (-0.72, 0.3014, None),
    (-0.4, 0.155, 1.62),  # 15
    (-1.61355, 0.2811, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US3833290A/example-1")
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
