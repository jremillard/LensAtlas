"""Zoom lens, 8 elements, 36.023 to 68.795 mm, f/3.5. Optiland 0.7.1.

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

POSITIONS = {  # d6, d16
    1: (33.561, 43.221108),
    2: (14.818, 52.511639),
    3: (0.761, 65.816423),
}


def rows(d6, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (46.411, 1.5, 1.713),  # 1
        (25.766, 6.1, None),
        (136.271, 2.3, 1.6968),
        (37.166, 8.3, None),
        (34.764, 3.8, 1.80518),  # 5
        (51.636, d6, None),
        (86.016, 3.1, 1.4645),
        (-426.543, 0.1, None),
        (32.028, 5.3, 1.52),
        (-365.381, 0.1, None),  # 10
        (20.985, 5.8, 1.52),
        (54.8, 4.0, None),
        (-229.491, 1.5, 1.80518),
        (18.432, 4.5, None),
        (103.23, 3.6, 1.6727),  # 15
        (-40.525, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4155629A/example-1")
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
