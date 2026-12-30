"""Lens for a liquid crystal projector with Fresnel field lens, F/2.4. Optiland 0.7.1.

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
    (52.60721, 10.0, 1.7433),  # 1
    (432.3881, 9.86, None),
    (-116.9987, 3.5, 1.6477),
    (48.35515, 7.65, None),
    (524.1694, 4.0, 1.6398),  # 5
    (49.22544, 15.0, 1.744),
    (-76.51684, 93.95, None),
    (INF, 2.1, 1.492),
    (-66.0, 2.520155, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US5768032A/table")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
out["f_tessar"] = focal_length(build(ROWS[0:7]))
out["f_fresnel"] = focal_length(build(ROWS[7:9]))
print(json.dumps(out))
