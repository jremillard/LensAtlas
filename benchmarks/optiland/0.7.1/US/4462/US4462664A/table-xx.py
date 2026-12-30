"""Zoom lens, 14 elements, 38 mm, f/2.95. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (84.075, 2.0, 1.824),  # 1
    (35.07, 10.644, 1.487),
    (INF, 0.2, None),
    (42.216, 7.293, 1.64),
    (-551.202, 1.417, None),  # 5
    (3577.318, 1.5, 1.773),
    (22.455, 4.403, None),
    (-36.651, 1.5, 1.697),
    (23.13, 4.494, 1.847),
    (305.162, 27.789, None),  # 10
    (182.035, 3.349, 1.805),
    (-83.526, 0.2, None),
    (31.013, 6.56, 1.487),
    (-39.407, 1.5, 1.789),
    (83.438, 19.239, None),  # 15
    (24.898, 5.344, 1.592),
    (131.219, 4.888, None),
    (51.764, 1.5, 1.805),
    (22.511, 1.477, None),
    (32.129, 6.196, 1.599),  # 20
    (-44.403, 6.0, None),
    (-18.935, 1.2, 1.764),
    (31.004, 7.807, 1.692),
    (-31.715, 38.596006, None),  # 24
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4462664A/table-xx")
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
