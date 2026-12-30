"""Camera lens, 11 elements, 50.709 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (53.45, 7.15, 1.83481),  # 1
    (26.92, 2.96, None),
    (44.48, 4.48, 1.84666),
    (22.41, 7.08, None),
    (124.3, 9.52, 1.6393),  # 5
    (-35.87, 9.99, 1.48749),
    (39.13, 10.0, 1.65844),
    (-11600.0, 3.71, None),
    (-61.82, 4.01, 1.62041),
    (-28.89, 13.9, None),  # 10
    (INF, 8.14, None),
    (26.81, 4.99, 1.84666),
    (30.42, 6.16, None),
    (-277.9, 1.29, 1.6398),
    (22.35, 14.0, 1.497),  # 15
    (-16.64, 1.59, 1.6393),
    (-39.88, 0.2, None),
    (-87.65, 2.32, 1.83481),
    (-60.61, 61.19771, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8593740B2/example-5")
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
