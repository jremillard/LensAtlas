"""Camera lens, 10 elements, 100 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (182.84, 17.55, 1.55963),  # 1
    (759.17, 0.41, None),
    (167.27, 5.71, 1.59551),
    (46.301, 19.59, None),
    (146.85, 9.39, 1.60342),  # 5
    (239.1, 5.31, None),
    (227.26, 3.67, 1.691),
    (55.325, 10.03, None),
    (125.15, 59.88, 1.7847),
    (-323.38, 8.98, None),  # 10
    (552.17, 3.67, 1.686),
    (124.22, 19.83, 1.713),
    (-78.877, 4.49, None),
    (-90.814, 4.08, 1.80518),
    (173.22, 3.84, None),  # 15
    (-413.99, 10.06, 1.72),
    (-81.051, 0.41, None),
    (-542.06, 8.62, 1.72),
    (-138.16, 157.86389, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4291951A/embodiment-1")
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
