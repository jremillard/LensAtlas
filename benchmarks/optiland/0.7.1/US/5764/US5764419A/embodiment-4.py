"""Zoom projection lens, 14 elements, 105.99 to 213.942 mm. Optiland 0.7.1.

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
DISTANCE = 10000.0  # of the object

POSITIONS = {  # d5, d10, d12, d17, d27
    1: (3.425, 40.919, 3.303, 113.735, 43.315),
    2: (42.937, 2.778, 1.933, 113.735, 43.315),
}


def rows(d5, d10, d12, d17, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (202.6038, 4.0, 1.80518),  # 1
        (114.599, 12.5, 1.5168),
        (-1845.3489, 0.2, None),
        (101.18169, 11.0, 1.5168),
        (1191.4361, d5, None),  # 5
        (358.77826, 3.0, 1.7725),
        (59.05219, 30.0, None),
        (-76.08195, 3.0, 1.58913),
        (83.466, 7.0, 1.80518),
        (-16832.923, d10, None),  # 10
        (-139.62543, 2.0, 1.5168),
        (466.17719, d12, None),
        (215.18027, 5.0, 1.64769),
        (-110.33308, 0.2, None),
        (40.68994, 7.0, 1.54072),  # 15
        (-290.06, 3.2, 1.8061),
        (44.49188, d17, None),
        (-336.21341, 9.0, 1.497),
        (-169.84372, 0.2, None),
        (821.06688, 19.0, 1.497),  # 20
        (-130.20462, 0.3, None),
        (372.79919, 20.0, 1.497),
        (-134.73474, 4.0, 1.7618),
        (-374.52828, 10.0, None),
        (INF, 110.0, 1.5168),  # 25
        (INF, 185.0, 1.5152),
        (INF, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5764419A/embodiment-4")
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
lens = build(table, distance=DISTANCE)
out["image_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=DISTANCE)
out["image_2"] = focus(lens)
print(json.dumps(out))
