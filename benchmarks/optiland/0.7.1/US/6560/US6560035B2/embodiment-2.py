"""Zoom lens, 7 elements, 28.5 to 118 mm, f/5.6 to 12.8. Optiland 0.7.1.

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

POSITIONS = {  # d3, d8, d12
    1: (2.9, 11.56, 7.984286),
    2: (1.0, 4.57, 42.708163),
    3: (0.4, 2.92, 71.2649),
    4: (0.25, 2.55, 81.960279),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (0.0, 7.0567e-05, -2.8033e-07, 3.5e-09),
    9: (0.0, 6.9024e-05, -5.805e-07, 1.3772e-08),
}  # fmt: skip


def rows(d3, d8, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (-18.627, 1.2, 1.7433),  # 1
        (88.739, 1.92, 1.70299),
        (-88.739, d3, None),
        (16.422, 5.11, 1.48749),
        (-10.291, 1.5, 1.845),  # 5
        (-54.987, 0.3, None),
        (55.785, 2.8, 1.7275),
        (-16.552, d8, None),
        (-62.14, 2.69, 1.58547),
        (-23.39, 4.42, None),  # 10
        (-10.028, 1.4, 1.775),
        (-124.701, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6560035B2/embodiment-2")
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
print(json.dumps(out))
