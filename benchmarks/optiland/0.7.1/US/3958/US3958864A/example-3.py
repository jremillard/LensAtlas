"""Camera lens, 8 elements, 1 mm, f/2.3. Optiland 0.7.1.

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
    (2.0864, 0.1022, 1.623),  # 1
    (0.7487, 0.341, None),
    (-4.384, 0.2463, 1.685),
    (-2.2654, 0.0025, None),
    (1.0208, 0.0575, 1.744),  # 5
    (0.6236, 0.245, None),
    (1.0135, 0.5112, 1.744),
    (-1.169, 0.2035, 1.596),
    (-1.2761, 0.2186, None),
    (-0.8662, 0.0407, 1.847),  # 10
    (1.7584, 0.0739, None),
    (-1.4808, 0.1207, 1.731),
    (-0.7486, 0.0028, None),
    (5.15, 0.1428, 1.729),
    (-1.11751, 1.2587, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US3958864A/example-3")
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
