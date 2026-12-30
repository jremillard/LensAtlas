"""Fisheye lens, 9 elements, 1 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (5.4137, 0.1305, 1.713),  # 1
    (0.8952, 0.5754, None),
    (2.7567, 0.0979, 1.62041),
    (0.7612, 0.3269, None),
    (1.4529, 0.4248, 1.59551),  # 5
    (-0.9234, 0.0979, 1.61762),
    (-4.4441, 0.0063, None),
    (2.8495, 0.1632, 1.59551),
    (-3.4232, 0.0653, 1.744),
    (3.3546, 0.1305, None),  # 10
    (INF, 0.0916, 1.5186),
    (INF, 0.1958, None),
    (-5.6068, 0.3269, 1.497),
    (-1.0073, 0.0063, None),
    (3.2416, 0.2943, 1.48749),  # 15
    (-0.8347, 0.0916, 1.84666),
    (-1.6847, 2.365157, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4256373A/embodiment-5")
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
