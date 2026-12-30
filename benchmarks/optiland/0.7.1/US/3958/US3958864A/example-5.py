"""Camera lens, 8 elements, 1 mm, f/2.07. Optiland 0.7.1.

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
    (1.8588, 0.0566, 1.623),  # 1
    (0.8055, 0.3646, None),
    (-2.7587, 0.553, 1.644),
    (-2.0255, 0.0034, None),
    (0.8573, 0.0601, 1.784),  # 5
    (0.6001, 0.3053, None),
    (0.9508, 0.4842, 1.744),
    (-0.7125, 0.0775, 1.664),
    (-2.5621, 0.23425, None),
    (-0.9797, 0.0434, 1.847),  # 10
    (1.5456, 0.0664, None),
    (-3.037, 0.1024, 1.727),
    (-0.7763, 0.0057, None),
    (63.57, 0.1201, 1.776),
    (-1.326092, 1.2586, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US3958864A/example-5")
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
