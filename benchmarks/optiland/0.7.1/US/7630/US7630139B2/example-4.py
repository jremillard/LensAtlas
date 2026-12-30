"""Zoom lens, 13 elements, 4.743 to 32.255 mm, f/3.5 to 5.71. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16
EPD = 0.24  # no value depends on it

POSITIONS = {  # d7, d12, d15, d21, d23, d27
    1: (15.7224, 0.5813, 3.5781, 7.3623, 1.246, 0.497589),
    2: (7.0198, 10.1911, 2.6708, 4.1109, 4.4974, 0.497484),
    3: (0.6203, 18.2614, 1.0, 0.8, 7.8083, 0.496862),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -6.0052e-05, -5.8498e-07, 4.9028e-09, -4.2864e-11),
    19: (0.0, 0.0010793, 5.4093e-05, -1.7859e-06, 3.5533e-07),
    24: (0.0, -0.0059892, 0.0012134, -7.4232e-05, 1.4475e-06),
    25: (0.0, -0.010626, 0.0021606, -0.00013377, 2.6619e-06),
}  # fmt: skip


def rows(d7, d12, d15, d21, d23, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (70.982, 0.7, 1.85135),  # 1
        (11.768, 3.9, None),
        (INF, 15.4, 1.90366),
        (INF, 0.1, None),
        (23.326, 2.13, 1.92286),  # 5
        (-117.343, 0.6, 1.71736),
        (16.15, d7, None),
        (20.673, 2.56, 1.62299),
        (-13.212, 0.6, 1.84666),
        (-52.878, 0.1, None),  # 10
        (22.525, 1.56, 1.72916),
        (-67.109, d12, None),
        (-12.096, 0.6, 1.7433),
        (4.474, 1.2, 1.92286),
        (7.56, d15, None),  # 15
        (INF, 0.5, None),
        (4.847, 6.0, 1.497),
        (-4.516, 0.4, 1.81474),
        (-24.761, 0.1, None),
        (13.489, 1.66, 1.58913),  # 20
        (-12.367, d21, None),
        (-12.497, 0.4, 1.713),
        (14.547, d23, None),
        (-54.952, 1.5, 1.607),
        (-9.727, 0.5, None),  # 25
        (INF, 0.5, 1.5168),
        (INF, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7630139B2/example-4")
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
