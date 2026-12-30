"""Camera lens, 9 elements, 28.6 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (42.16, 5.7, 1.487),  # 1
    (384.104, 0.3, None),
    (35.935, 2.8, 1.487),
    (11.488, 4.032, None),
    (26.721, 2.0, 1.517),  # 5
    (15.51, 14.343, None),
    (39.692, 3.2, 1.689),
    (925.392, 2.973, None),
    (-76.847, 2.164, 1.847),
    (97.091, 1.75, None),  # 10
    (-75.162, 4.549, 1.8),
    (-21.352, 4.098, None),
    (37.634, 2.7, 1.722),
    (32.248, 2.0, None),
    (70.613, 8.4, 1.641),  # 15
    (-18.94, 2.7, 1.805),
    (-42.358, 39.2, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4099849A/table-v")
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
