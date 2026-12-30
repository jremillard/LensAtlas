"""Zoom lens, 6 elements, 3.4 to 19.3 mm, f/4.1 to 5.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.17  # no value depends on it

POSITIONS = {  # d4, d8, d9, d13, d15
    1: (0.8, 6.461, 2.397, 1.084, 2.497698),
    2: (4.864, 3.604, 1.437, 2.933, 2.492364),
    3: (8.554, 0.9, 1.3, 4.184, 2.492275),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    7: (0.0, -0.0013551, 0.0044693, -0.0050477, 0.0023757, -0.00034931),
    8: (0.0, -0.0064755, 0.0035527, -0.0041239, 0.0018282, -0.00026989),
    12: (0.0, -0.053322, 0.0041161, -0.0084613, 0.0047749, -0.0010144),
    13: (0.0, -0.034433, 0.010406, -0.0073665, 0.0051159, -0.00095123),
}  # fmt: skip


def rows(d4, d8, d9, d13, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (10.242, 0.55, 1.8335),  # 1
        (7.03, 0.275, None),
        (7.438, 1.839, 1.7725),
        (65.016, d4, None),
        (-61.856, 0.6, 1.7725),  # 5
        (2.127, 1.175, None),
        (-46.311, 0.878, 1.8335),
        (-10.482, d8, None),
        (INF, d9, None),
        (2.115, 1.538, 1.48749),  # 10
        (-106.252, 0.801, None),
        (-36.258, 0.5, 1.8335),
        (9.906, d13, None),
        (INF, 4.2, 1.5168),
        (INF, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6028717A/embodiment-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^2
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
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
