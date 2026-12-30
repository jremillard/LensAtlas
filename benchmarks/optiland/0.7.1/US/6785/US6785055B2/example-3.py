"""Zoom lens, 14 elements, 26.5 to 30.69 mm, f/2.48 to 2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 18
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d11, d13, d18, d24, d32
    1: (3.0, 3.0, 11.5, 14.6, 6.4, 0.574),
    2: (3.201, 7.087, 7.212, 17.352, 3.648, 0.574),
    3: (3.672, 10.92, 2.908, 20.22, 0.78, 0.574),
}


def rows(d8, d11, d13, d18, d24, d32):
    """Surfaces 1 to 32: radius, thickness, index."""
    return [
        (69.9, 2.5, 1.713),  # 1
        (33.336, 7.7, None),
        (138.36, 5.7, 1.744),
        (-89.42, 0.2, None),
        (95.654, 1.9, 1.62041),  # 5
        (26.475, 12.5, None),
        (-26.986, 1.7, 1.713),
        (-57.186, d8, None),
        (-46.699, 1.8, 1.71736),
        (98.548, 9.5, 1.7725),  # 10
        (-36.381, d11, None),
        (51.0, 5.2, 1.805),
        (-560.03, d13, None),
        (89.78, 1.4, 1.62041),
        (20.52, 2.1, None),  # 15
        (24.578, 2.8, 1.7552),
        (39.25, 6.0, None),
        (INF, d18, None),
        (289.436, 8.2, 1.4931),
        (-26.602, 1.2, None),  # 20
        (-28.898, 1.9, 1.8061),
        (108.692, 4.6, None),
        (-387.627, 7.8, 1.4931),
        (-39.054, d24, None),
        (318.607, 7.5, 1.4931),  # 25
        (-59.95, 0.2, None),
        (67.334, 7.9, 1.4931),
        (-153.244, 25.61, None),
        (INF, 26.0, 1.5168),
        (INF, 5.0, None),  # 30
        (INF, 3.0, 1.50847),
        (INF, d32, None),  # 32
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6785055B2/example-3")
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
