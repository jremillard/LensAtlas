"""Camera lens, 11 elements, 100 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (349.515, 33.883, 1.618),  # 1
    (1026.524, 0.485, None),
    (134.82, 5.825, 1.618),
    (76.01, 36.65, None),
    (122.5, 5.825, 1.618),  # 5
    (77.874, 15.631, None),
    (160.796, 5.874, 1.618),
    (79.277, 19.417, None),
    (INF, 7.282, 1.51633),
    (INF, 2.427, None),  # 10
    (358.447, 10.874, 1.6968),
    (277.141, 78.35, 1.80518),
    (-611.117, 13.592, None),
    (614.078, 56.699, 1.72),
    (-152.981, 0.388, None),  # 15
    (-465.534, 5.825, 1.84666),
    (198.544, 15.243, None),
    (INF, 5.825, 1.84666),
    (386.976, 31.893, 1.618),
    (-162.636, 0.485, None),  # 20
    (291.641, 29.612, 1.757),
    (-449.447, 181.155, None),  # 22
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US4095873A/example-3")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
out["f_a"] = focal_length(build(ROWS[0:8]))
print(json.dumps(out))
