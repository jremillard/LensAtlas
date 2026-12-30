"""Zoom lens, 15 elements, 100 to 400 mm, f/5.6. Optiland 0.7.1.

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

POSITIONS = {  # d9, d14, d17, d26
    1: (2.19, 79.29, 10.98, 65.301562),
    2: (43.59, 3.34, 45.53, 65.337708),
}


def rows(d9, d14, d17, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (129.904, 6.6, 1.48749),  # 1
        (318.452, 0.8, None),
        (71.844, 9.6, 1.48749),
        (214.556, 0.8, None),
        (84.735, 3.8, 1.68893),  # 5
        (54.895, 19.82, None),
        (95.033, 10.9, 1.48749),
        (-116.643, 3.3, 1.60342),
        (-500.224, d9, None),
        (-474.527, 1.8, 1.7725),  # 10
        (51.878, 4.0, None),
        (-53.307, 2.0, 1.6968),
        (55.43, 4.2, 1.84666),
        (-453.287, d14, None),
        (102.639, 6.1, 1.48749),  # 15
        (-41.72, 2.2, 1.72047),
        (-77.12, d17, None),
        (51.93, 4.4, 1.48749),
        (510.371, 2.2, 1.76182),
        (161.105, 63.53, None),  # 20
        (74.719, 3.2, 1.60342),
        (351.079, 4.38, None),
        (-38.483, 1.8, 1.7725),
        (95.009, 0.2, None),
        (72.034, 5.6, 1.53172),  # 25
        (-53.11, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5448412A/example-3")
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
print(json.dumps(out))
