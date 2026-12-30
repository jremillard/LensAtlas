"""Zoom lens, 11 elements, 24.5 to 49.1 mm, f/4. Optiland 0.7.1.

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

POSITIONS = {  # d8, d18, d21
    1: (24.08, 3.57, 33.768492),
    2: (10.21, 8.75, 40.302048),
    3: (1.0, 17.49, 48.885741),
}


def rows(d8, d18, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (88.532, 4.5, 1.60311),  # 1
        (370.171, 0.18, None),
        (53.947, 1.4, 1.7885),
        (19.655, 8.2, None),
        (203.092, 1.2, 1.7885),  # 5
        (27.921, 5.46, None),
        (30.078, 3.5, 1.75),
        (71.061, d8, None),
        (61.542, 2.64, 1.60311),
        (-101.673, 0.1, None),  # 10
        (22.82, 3.11, 1.60311),
        (58.318, 3.35, None),
        (30.599, 2.0, 1.72),
        (59.932, 2.0, None),
        (-52.467, 2.8, 1.74),  # 15
        (21.308, 2.1, None),
        (-817.734, 3.4, 1.56567),
        (-21.194, d18, None),
        (48.178, 3.52, 1.60311),
        (-74.152, 0.8, 1.64769),  # 20
        (179.878, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4465343A/embodiment-3")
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
