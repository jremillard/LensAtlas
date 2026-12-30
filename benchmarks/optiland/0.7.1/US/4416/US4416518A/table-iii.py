"""Zoom lens, 10 elements, 7.9 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10  # not given in the patent
EPD = 0.4  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-0.864111, -0.000101718, -1.33362e-07, -1.23607e-08, 1.19575e-10),
    8: (-0.0687745, 2.05245e-06, -4.29973e-08, 1.41858e-09, -1.73662e-11),
    10: (-5.06288, -7.45166e-05, -2.89507e-07, 1.75248e-09, -5.15778e-11),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (115.145, 2.935, 1.723153),  # 1
    (46.191, 11.768, 1.622857),
    (-248.84, 0.05, None),
    (63.147, 5.243, 1.622857),
    (135.414, 2.507, None),  # 5
    (-19.756, 0.688, 1.591288),
    (11.786, 3.279, None),
    (237.568, 1.68, 1.584777),
    (-51.002, 59.431, None),
    (42.857, 2.329, 1.584777),  # 10
    (-31.066, 7.373, None),
    (550.809, 3.487, 1.622857),
    (-16.221, 0.04, None),
    (-401.781, 0.788, 1.812529),
    (13.928, 1.259, None),  # 15
    (42.759, 2.2, 1.622857),
    (-26.586, 0.05, None),
    (INF, 26.5, 1.518727),
    (INF, 4.25, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4416518A/table-iii")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
