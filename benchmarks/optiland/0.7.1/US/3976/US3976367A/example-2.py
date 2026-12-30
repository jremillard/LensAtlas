"""Camera lens, 13 elements, 100 mm, f/2.8. Optiland 0.7.1.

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
    (219.2, 5.84, 1.6968),  # 1
    (110.9, 78.58, None),
    (2434.5, 39.0, 1.5955),
    (-369.4, 0.53, None),
    (132.9, 8.91, 1.6237),  # 5
    (59.3, 37.58, None),
    (185.1, 14.6, 1.8061),
    (85.4, 12.17, None),
    (INF, 3.89, 1.5168),
    (INF, 4.86, None),  # 10
    (420.8, 11.44, 1.834),
    (92.6, 20.88, 1.7552),
    (-165.7, 7.3, None),
    (134.7, 24.34, 1.5892),
    (-211.6, 1.85, None),  # 15
    (35056.8, 8.42, 1.8051),
    (77.4, 13.13, 1.67),
    (169.7, 9.73, None),
    (-3408.3, 17.72, 1.6134),
    (-105.6, 0.43, None),  # 20
    (299.0, 5.89, 1.8466),
    (106.5, 14.6, None),
    (841.8, 18.45, 1.5891),
    (-147.5, 183.95, None),  # 24
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US3976367A/example-2")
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
out["f_b"] = focal_length(build(ROWS[0:13]))
out["f_c"] = focal_length(build(ROWS[0:15]))
print(json.dumps(out))
