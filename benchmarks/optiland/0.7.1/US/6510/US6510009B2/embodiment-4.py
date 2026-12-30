"""Wide-angle zoom lens for a compact camera, 7 elements, 28.9 to 78.3 mm, f/5.7 to 10.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d15
    1: (13.16675, 7.1366),
    2: (6.70712, 25.4147),
    3: (2.19181, 60.0056),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -0.00017665, -1.3885e-06, -6.1087e-09),
}  # fmt: skip


def rows(d9, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (-24.2912, 2.9256, 1.79952),  # 1
        (32.1548, 0.6573, None),
        (25.5343, 2.3, 1.52542),
        (29.5368, 0.4101, None),
        (39.4901, 4.4116, 1.48749),  # 5
        (-21.7824, 0.3, None),
        (53.9751, 5.3218, 1.48749),
        (-13.3, 1.0, None),
        (INF, d9, None),
        (-227.8759, 4.0397, 1.48749),  # 10
        (-15.7077, 0.3, None),
        (-23.593, 1.1, 1.6968),
        (-110.2801, 4.1298, None),
        (-12.0, 1.8, 1.6968),
        (-95.5993, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6510009B2/embodiment-4")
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
