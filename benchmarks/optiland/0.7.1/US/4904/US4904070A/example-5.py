"""Telephoto lens, 8 elements, 100 mm, f/4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (44.513, 3.6, 1.497),  # 1
    (-53.637, 1.43, None),
    (-48.905, 1.03, 1.7859),
    (289.532, 0.26, None),
    (28.878, 2.88, 1.497),  # 5
    (328.636, 17.52, None),
    (19.938, 0.9, 1.6935),
    (9.779, 3.0, 1.48749),
    (60.73, 5.84, None),
    (33.01, 1.28, 1.76182),  # 10
    (565.744, 0.54, None),
    (-1371.341, 0.64, 1.6968),
    (11.602, 17.5, None),
    (-11.96, 1.28, 1.56444),
    (-10.927, 19.206982, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4904070A/example-5")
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
