"""Projection zoom lens, 29 elements, 13.842 to 17.46 mm, f/2.425 to 2.605. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 46
EPD = 0.69  # no value depends on it

POSITIONS = {  # d33, d39, d45, d58
    1: (34.784, 29.58, 28.649, 2.0),
    2: (33.658, 17.929, 32.403, 11.025),
    3: (34.084, 2.0, 35.267, 23.663),
}


def rows(d33, d39, d45, d58):
    """Surfaces 1 to 65: radius, thickness, index."""
    return [
        (98.016, 7.6, 1.6968),  # 1
        (66.278, 20.46, None),
        (76.743, 15.564, 1.834),
        (165.373, 0.3, None),
        (49.189, 3.6, 1.95375),  # 5
        (29.322, 9.275, None),
        (47.719, 2.268, 1.91082),
        (22.358, 13.331, None),
        (-47.366, 2.2, 1.8061),
        (80.64, 18.545, None),  # 10
        (-221.994, 6.493, 1.72916),
        (-49.285, 25.321, None),
        (71.059, 5.148, 1.80518),
        (-130.354, 24.545, None),
        (-38.565, 2.0, 1.90366),  # 15
        (81.078, 1.995, None),
        (95.441, 10.41, 1.437),
        (-35.162, 0.3, None),
        (54.081, 10.2, 1.437),
        (-66.043, 0.3, None),  # 20
        (141.071, 2.1, 1.90366),
        (40.441, 1.887, None),
        (37.999, 12.742, 1.437),
        (-86.935, 0.3, None),
        (60.957, 7.966, 1.497),  # 25
        (-146.956, 5.531, None),
        (-41.372, 2.3, 1.62004),
        (47.827, 20.088, None),
        (146.201, 10.309, 1.80518),
        (-104.508, 30.673, None),  # 30
        (45.25, 10.075, 1.80518),
        (79.709, 8.299, None),
        (INF, d33, None),
        (-57.432, 6.167, 1.80518),
        (-38.735, 3.444, None),  # 35
        (-29.772, 2.441, 1.59282),
        (-8921.06, 16.534, None),
        (-156.608, 10.454, 1.48749),
        (-37.932, d39, None),
        (-859.442, 5.266, 1.90366),  # 40
        (-81.849, 5.289, None),
        (-46.231, 2.4, 1.80518),
        (-101.611, 3.254, None),
        (-364.986, 7.097, 1.5168),
        (-49.543, d45, None),  # 45
        (INF, 6.721, None),
        (-35.421, 1.3, 1.72916),
        (141.441, 19.326, None),
        (-120.382, 7.443, 1.437),
        (-43.995, 0.3, None),  # 50
        (69.854, 11.444, 1.437),
        (-66.691, 0.3, None),
        (185.279, 8.152, 1.497),
        (-78.804, 4.189, None),
        (-56.876, 2.4, 1.6968),  # 55
        (66.695, 2.642, None),
        (83.143, 10.893, 1.497),
        (-73.489, d58, None),
        (89.563, 6.606, 1.497),
        (-6373.246, 14.3, None),  # 60
        (INF, 85.0, 1.5168),
        (INF, 5.0, None),
        (INF, 3.0, 1.48749),
        (INF, 1.0, None),
        (INF, 0.5, None),  # 65
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10401596B2/example-2")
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
# The patent leaves out the minus sign.
out["f_1"] = abs(focal_length(lens))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = abs(focal_length(lens))
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = abs(focal_length(lens))
print(json.dumps(out))
