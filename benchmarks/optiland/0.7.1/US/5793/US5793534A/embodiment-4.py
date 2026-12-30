"""Zoom lens, embodiment 4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d15, d21
    1: (5.7535, 6.8599, 6.609),
    2: (1.0, 1.3037, 30.366),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (54.3832934474, -6.562234374127e-06, 7.219504244675e-08, -4.088911196167e-10, 7.407278977319e-13),
    7: (-29.1298141709, 0.0001928969611912, -1.724756285323e-06, 1.133262480951e-08, 1.048614616561e-10),
    15: (-6.170735906, -0.0001468424522712, 1.126824384675e-06, -9.569454336483e-09, 4.169232591678e-11),
}  # fmt: skip


def rows(d4, d15, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (138.734, 1.5, 1.66892),  # 1
        (16.052, 2.43, None),
        (32.416, 2.85, 1.84666),
        (-530.419, d4, None),
        (22.305, 3.49, 1.5924),  # 5
        (-11.099, 1.5, 1.7995),
        (28.922, 1.53, None),
        (INF, 1.3, None),
        (-48.839, 1.23, 1.80518),
        (-71.071, 0.15, None),  # 10
        (-58.244, 1.49, 1.72),
        (-17.96, 0.74, None),
        (59.422, 2.67, 1.84666),
        (23.482, 5.0, 1.6935),
        (-16.732, d15, None),  # 15
        (-48.609, 2.5, 1.84666),
        (-21.333, 0.12, None),
        (-61.962, 1.51, 1.8045),
        (45.574, 5.93, None),
        (-11.72, 1.5, 1.8042),  # 20
        (-36.823, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5793534A/embodiment-4")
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
print(json.dumps(out))
