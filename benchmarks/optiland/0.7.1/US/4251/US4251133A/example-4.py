"""Camera lens, 6 elements, 1 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (0.6209, 0.0409, 1.497),  # 1
    (-0.422, 0.0115, None),
    (-0.4043, 0.0142, 1.8061),
    (-3.6564, 0.0129, None),
    (0.4075, 0.0335, 1.497),  # 5
    (-2.0231, 0.2101, None),
    (0.0969, 0.0149, 1.58913),
    (0.0872, 0.0575, None),
    (0.2531, 0.0122, 1.5927),
    (-1.8597, 0.0068, None),  # 10
    (-2.8875, 0.0058, 1.7725),
    (0.1843, 0.388586, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4251133A/example-4")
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
