"""Camera lens, 7 elements, 200 mm, f/5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (33.3, 11.25, 1.7725),  # 1
    (103.04, 2.61, None),
    (-167.04, 4.25, 1.72151),
    (30.74, 3.57, None),
    (298.96, 1.86, 1.58144),  # 5
    (34.29, 9.0, 1.8061),
    (-78.09, 3.57, None),
    (INF, 5.36, None),
    (-334.71, 5.93, 1.69895),
    (-35.65, 2.64, None),  # 10
    (-31.08, 2.18, 1.883),
    (92.89, 0.29, None),
    (57.71, 7.46, 1.53256),
    (-349.81, 117.36118, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4840466A/example-1-with-auxiliary")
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
