"""Zoom lens, 4 elements, 39.18 to 102 mm, f/4 to 8.3. Optiland 0.7.1.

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

POSITIONS = {  # d4, d6, d8
    1: (4.02, 13.85, 12.867893),
    2: (10.25, 7.6, 35.022644),
    3: (13.16, 4.69, 57.482868),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, -1.37615e-06, -5.77215e-08, 1.00246e-09),
    2: (0.0, 1.06053e-05, -8.82891e-08, 1.51502e-09),
    5: (0.0, -0.000264782, -2.2831e-06, -2.0533e-08),
    6: (0.0, -9.85591e-06, 1.40264e-07, 1.13491e-08),
    7: (0.0, 8.35198e-05, 8.6179e-07, -6.86891e-09),
    8: (0.0, 2.1277e-05, -5.59959e-08, -7.65894e-10),
}  # fmt: skip


def rows(d4, d6, d8):
    """Surfaces 1 to 8: radius, thickness, index."""
    return [
        (-85.249, 1.5, 1.58547),  # 1
        (83.053, 0.75, None),
        (15.237, 4.62, 1.48749),
        (-2524.754, d4, None),
        (-16.153, 6.4, 1.56907),  # 5
        (-9.702, d6, None),
        (-11.909, 1.5, 1.72916),
        (-55.343, d8, None),  # 8
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5434711A/example-5")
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
