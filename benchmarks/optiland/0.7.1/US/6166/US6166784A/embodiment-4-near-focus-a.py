"""Endoscope lens with switchable liquid crystal lenses, focused at 3.7 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.077  # no value depends on it
DISTANCE = 3.7  # of the object

ROWS = [  # radius, thickness, index
    (INF, 0.46, 1.88),  # 1
    (1.009, 0.83, None),
    (5.908, 2.12, 1.77),
    (-2.0, 0.1, None),
    (INF, 0.0, None),  # 5
    (INF, 0.3, 1.56),
    (INF, 0.014, 1.76),
    (-16.304, 0.25, 1.56),
    (16.304, 0.014, 1.52),
    (INF, 0.3, 1.56),  # 10
    (INF, 0.03, None),
    (INF, 0.4, 1.52),
    (INF, 0.03, None),
    (INF, 0.62, 1.51),
    (INF, 0.079, None),  # 15
    (5.772, 1.3, 1.7),
    (-1.273, 0.28, 1.85),
    (-5.02, 0.1, None),
    (INF, 0.4, 1.52),
    (INF, 0.89, None),  # 20
    (INF, 1.0, 1.52),
    (INF, 1.25, 1.52),
    (INF, 0.1177735, None),  # 23
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6166784A/embodiment-4-near-focus-a")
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
lens = build(ROWS, distance=DISTANCE)
out["bf"] = focus(lens)
print(json.dumps(out))
