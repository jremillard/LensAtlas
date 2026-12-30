"""End lens of the illumination of a stereo microscope, 90 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.48  # um
STOP = 2
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 10.0, None),  # 1
    (INF, -10.0, None),
    (55.145, 2.5, 1.60711),
    (27.637, 11.0, None),
    (INF, 15.0, 1.52236),  # 5
    (INF, 15.0, 1.52236),
    (INF, 5.0, None),
    (INF, 8.5, 1.49267),
    (-41.831, 8.0, None),
    (INF, 16.0, 1.52236),  # 10
    (INF, 16.0, 1.52236),
    (INF, 6.5, None),
    (119.5, 8.5, 1.49267),
    (INF, 3.5, None),
    (INF, 16.0, 1.52236),  # 15
    (INF, 16.0, 1.52236),
    (INF, 78.0, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6809861B2/table-5")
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
