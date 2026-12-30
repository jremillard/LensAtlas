"""Camera zoom lens, 3 elements, 29 to 42.97 mm. Optiland 0.7.1.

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

POSITIONS = {  # d2, d4, d6
    1: (4.62, 1.58, 24.49),
    2: (1.5, 3.5, 32.9),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-1.12558, -0.00071136, -4.2622e-06, 1.90307e-07, -2.3773e-09),
    2: (-1.83774, -0.0012195, -4.05204e-06, -6.3101e-07, 5.4171e-09),
    3: (-1.136149, -3.3942e-05, 5.7651e-06, -1.3395e-06, 0.0),
    4: (2.449, -7.8431e-05, -0.000302, 0.0, 2.784e-07),
    5: (2.19899, -0.00014357, -0.00024444, 4.97866e-05, -2.9364e-06),
}  # fmt: skip


def rows(d2, d4, d6):
    """Surfaces 1 to 6: radius, thickness, index."""
    return [
        (6.155, 1.5, 1.5336),  # 1
        (3.664, d2, None),
        (4.088, 3.7, 1.49116),
        (5.652, d4, None),
        (11.67, 1.5, 1.49116),  # 5
        (31.048, d6, None),  # 6
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5357374A/embodiment-3")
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
