"""Camera lens, 7 elements, 134.891 mm, f/2.06. Optiland 0.7.1.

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
    (59.232, 14.0, 1.6935),  # 1
    (-559.42, 3.0, 1.64831),
    (391.8626, 10.0, None),
    (47.557, 8.0, 1.72),
    (86.869, 3.0, None),  # 5
    (606.559, 3.0, 1.75692),
    (33.3406, 10.0, None),
    (INF, 30.0, None),
    (-33.889, 3.0, 1.68893),
    (-141.658, 5.0, None),  # 10
    (-148.666, 5.0, 1.76684),
    (-45.006, 1.0, None),
    (134.712, 4.0, 1.79668),
    (-210.1268, 6.5102, None),
    (INF, 2.0, 1.5168),  # 15
    (INF, 55.8969, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5781340A/embodiment-3")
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
