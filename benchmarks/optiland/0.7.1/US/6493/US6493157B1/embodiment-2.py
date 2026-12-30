"""Camera lens, 8 elements, 4.74 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.24  # no value depends on it

ROWS = [  # radius, thickness, index
    (19.7106, 5.2, 1.833954),  # 1
    (49.4265, 0.2, None),
    (10.2466, 2.21, 1.696775),
    (5.2606, 2.25, None),
    (67.0899, 1.2, 1.785864),  # 5
    (5.6246, 2.3, None),
    (-43.9635, 4.35, 1.846587),
    (-14.3713, 3.94, None),
    (INF, 1.2, None),
    (7.2097, 3.09, 1.743966),  # 10
    (-7.2097, 1.2, 1.846587),
    (6.799, 0.65, None),
    (42.4006, 2.8, 1.772469),
    (-10.3563, 0.2, None),
    (8.6182, 3.1, 1.804359),  # 15
    (-129.739, 2.0, None),
    (INF, 2.45, 1.516314),
    (INF, 1.99, None),
    (INF, -0.098641, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6493157B1/embodiment-2")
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
radius, thickness, index = ROWS[0]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[1][0], 0.0, None)]))
# From surface 16, the last one with power, with the plates as thickness / index.
out["bf"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in ROWS[15:-1])
print(json.dumps(out))
