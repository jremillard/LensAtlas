"""Projection zoom lens, 17 elements, 65.559 to 45.263 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 24
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d13, d17, d19, d23, d40
    1: (38.095, 46.064, 2.364, 98.741, 2.0, 0.857),
    2: (40.425, 95.152, 0.5, 49.193, 1.995, 0.176),
    3: (43.039, 137.688, 2.262, 2.5, 1.775, 0.309),
}


def rows(d9, d13, d17, d19, d23, d40):
    """Surfaces 1 to 40: radius, thickness, index."""
    return [
        (INF, 0.0, None),  # 1
        (176.662, 12.224, 1.5168),
        (INF, 6.0, None),
        (164.286, 8.136, 1.497),
        (72.127, 13.948, None),  # 5
        (810.287, 4.878, 1.497),
        (94.629, 14.897, None),
        (-136.664, 6.558, 1.6968),
        (136.664, d9, None),
        (INF, 7.16, 1.72342),  # 10
        (147.401, 2.207, None),
        (153.026, 16.721, 1.6968),
        (-118.984, d13, None),
        (-90.654, 4.327, 1.51742),
        (209.909, 2.987, None),  # 15
        (334.317, 10.252, 1.497),
        (-130.599, d17, None),
        (261.415, 11.243, 1.497),
        (-125.491, d19, None),
        (-202.538, 3.289, 1.497),  # 20
        (90.359, 1.306, None),
        (85.447, 6.617, 1.8061),
        (INF, d23, None),
        (INF, 67.718, None),
        (-63.915, 4.482, 1.883),  # 25
        (151.828, 2.545, None),
        (227.532, 10.035, 1.497),
        (-90.203, 3.086, None),
        (166.084, 12.957, 1.497),
        (-79.937, 0.7, None),  # 30
        (269.273, 4.011, 1.7433),
        (75.765, 2.492, None),
        (83.768, 11.174, 1.497),
        (-293.986, 0.7, None),
        (113.625, 6.982, 1.497),  # 35
        (INF, 19.0, None),
        (INF, 116.5, 1.5168),
        (INF, 5.0, None),
        (INF, 3.0, 1.48749),
        (INF, d40, None),  # 40
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8976457B2/example-10")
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
