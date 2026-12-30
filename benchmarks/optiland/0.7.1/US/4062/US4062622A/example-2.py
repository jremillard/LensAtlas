"""Wide-angle lens, 8 elements, 100 mm, f/4. Optiland 0.7.1.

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
    (231.621, 17.074, 1.62041),  # 1
    (690.278, 0.488, None),
    (94.2, 5.854, 1.62041),
    (39.421, 24.879, None),
    (104.883, 5.854, 1.62299),  # 5
    (40.09, 9.757, None),
    (160.983, 52.198, 1.71736),
    (-157.569, 9.757, None),
    (-487.829, 13.952, 1.63854),
    (-81.711, 0.537, None),  # 10
    (-229.279, 5.854, 1.80518),
    (138.348, 4.878, None),
    (9620.601, 13.025, 1.48749),
    (-58.393, 0.488, None),
    (-380.506, 8.342, 1.51633),  # 15
    (-156.056, 180.767455, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4062622A/example-2")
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
