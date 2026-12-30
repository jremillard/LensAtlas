"""Night vision lens, 10 elements, 161 mm, f/1.15. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (253.352, 10.16, 1.55671),  # 1
    (1086.865, 0.5, None),
    (201.378, 26.47, 1.53996),
    (-746.813, 5.72, 1.7495),
    (489.155, 0.5, None),  # 5
    (167.019, 22.61, 1.60738),
    (-601.153, 5.72, 1.62096),
    (200.507, 144.02, None),
    (53.592, 9.91, 1.55671),
    (-137.789, 3.56, 1.75693),  # 10
    (-410.218, 1.22, None),
    (INF, 1.84, None),
    (INF, 3.0, 1.54739),
    (INF, 39.507, 1.69895),
    (INF, 2.03, None),  # 15
    (3034.027, 3.05, 1.80518),
    (56.165, 3.963, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4329024A/table-6")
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
