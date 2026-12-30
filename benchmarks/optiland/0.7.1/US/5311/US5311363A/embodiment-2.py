"""Enlarger lens, 7 elements, 60.87 mm, f/6.5. Optiland 0.7.1.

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
DISTANCE = 465.46  # of the object

ROWS = [  # radius, thickness, index
    (55.121, 6.736, 1.73341),  # 1
    (26.064, 6.2, None),
    (-34.287, 3.11, 1.7725),
    (52.999, 13.56, 1.54895),
    (-37.44, 21.05, None),  # 5
    (77.306, 15.5, 1.51931),
    (-86.491, 40.5, None),
    (-180.01, 1.2, 1.78426),
    (97.87, 1.4, None),
    (555.69, 3.5, 1.497),  # 10
    (-54.202, 0.5, None),
    (75.911, 3.79, 1.48749),
    (-235.95, 117.4881, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5311363A/embodiment-2")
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
out["back_infinity"] = focus(lens)
print(json.dumps(out))
