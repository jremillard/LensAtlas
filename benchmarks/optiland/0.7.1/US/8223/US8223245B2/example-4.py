"""Camera lens, 6 elements, 16.23 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.81  # no value depends on it

ROWS = [  # radius, thickness, index
    (58.319, 2.49, 1.62588),  # 1
    (13.063, 3.35, None),
    (16.745, 4.5, 1.83481),
    (-53.904, 0.2, None),
    (8.82, 4.48, 1.83481),  # 5
    (17.819, 0.8, None),
    (51.089, 1.5, 1.92286),
    (5.596, 1.14, None),
    (INF, 0.2, None),
    (10.779, 1.59, 1.92286),  # 10
    (8.427, 1.95, None),
    (12.578, 2.38, 1.83481),
    (-18.168, 6.290978, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8223245B2/example-4")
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
