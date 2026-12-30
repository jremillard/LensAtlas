"""Zoom lens, 10 elements, 30.8 to 78.5 mm, f/4.1 to 10.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d12, d18
    1: (11.9284, 3.658431),
    2: (5.2487, 21.79018),
    3: (1.3583, 48.71103),
}


def rows(d12, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (21.607, 3.0, 1.5186),  # 1
        (53.566, 2.1, None),
        (-21.39, 1.6, 1.78797),
        (119.647, 2.0, None),
        (-71.239, 1.1, 1.77279),  # 5
        (9.865, 4.1, 1.717),
        (-29.068, 0.2, None),
        (23.924, 4.0, 1.54739),
        (-10.68, 1.1, 1.79504),
        (-17.795, 1.86, None),  # 10
        (-99.983, 1.1, 1.61272),
        (-45.987, d12, None),
        (-57.766, 3.3, 1.7495),
        (-16.773, 1.0, None),
        (-17.725, 1.0, 1.86994),  # 15
        (-278.298, 6.1, None),
        (-11.499, 1.2, 1.62041),
        (-26.533, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5144489A/embodiment-17")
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
