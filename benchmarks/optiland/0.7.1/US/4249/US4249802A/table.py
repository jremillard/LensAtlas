"""Camera for the back of the eye, 30 degrees. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (13.05, 7.0, 1.522489),  # 1
    (31.623, 4.8, 1.522489),
    (88.486, 99.5, None),
    (INF, 43.0, 1.5168),
    (INF, 17.0, None),  # 5
    (57.461, 3.5, 1.7618),
    (139.24, 15.3, None),
    (143.3, 3.5, 1.7618),
    (INF, 13.8, None),
    (17.783, 8.5, 1.5168),  # 10
    (-25.119, 3.1, 1.784701),
    (27.582, 5.8, None),
    (-19.81, 2.0, 1.522489),
    (20.684, 8.5, 1.58267),
    (-25.3, 130.3, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4249802A/table")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["image"] = focus(lens)
print(json.dumps(out))
