"""Camera lens, 11 elements, 34.71 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (162.044, 2.42, 1.75519),  # 1
    (1370.158, 0.2, None),
    (26.391, 4.47, 1.497),
    (301.416, 0.2, None),
    (25.288, 4.9, 1.618),  # 5
    (56.743, 2.35, None),
    (95.884, 5.0, 1.72046),
    (10.288, 6.88, None),
    (INF, 3.93, None),
    (-12.618, 2.0, 1.51633),  # 10
    (47.187, 10.54, 1.497),
    (-17.789, 3.25, None),
    (67.659, 2.0, 1.48749),
    (31.752, 8.62, 1.43857),
    (-27.667, 0.73, None),  # 15
    (29.79, 8.88, 1.497),
    (-1942.561, 1.58, None),
    (36.22, 10.17, 1.497),
    (-27.002, 1.5, 1.7495),
    (60.029, 7.0, None),  # 20
    (INF, 2.0, 1.5168),
    (INF, 2.4, None),  # 22
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8213096B2/example-2")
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
# From surface 20, the last one with power, with the plates as thickness / index.
out["bf"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in ROWS[19:-1])
print(json.dumps(out))
