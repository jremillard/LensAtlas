"""Zoom lens, 8 elements, 36.2 to 67.55 mm, f/4.52 to 7.66. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d10, d16
    1: (3.5, 10.159, 6.999165),
    2: (7.289, 6.37, 17.108392),
    3: (10.251, 3.407, 30.692986),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0, 4.7746e-05, 4.2452e-08, 5.5561e-10, -1.5989e-11),
}  # fmt: skip


def rows(d3, d10, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (13.664, 2.5185, 1.80518),  # 1
        (10.1341, 3.0742, 1.48749),
        (21.3556, d3, None),
        (INF, 1.8, None),
        (-9.2733, 1.0463, 1.58904),  # 5
        (-17.9885, 1.785, None),
        (351.4614, 3.131, 1.48749),
        (-12.1155, 0.2, None),
        (42.799, 2.0333, 1.56384),
        (-75.2257, d10, None),  # 10
        (-17.8272, 2.2, 1.65016),
        (-14.679, 0.2, None),
        (-30.6024, 1.4, 1.757),
        (-317.2613, 3.5, None),
        (-18.7554, 1.7, 1.713),  # 15
        (-83.4094, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5353159A/example-2")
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
