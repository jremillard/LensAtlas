"""Camera lens, 7 elements, 39 to 136 mm, f/4.33 to 10.99. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d10, d14
    1: (1.0, 18.0031, 7.831004),
    2: (12.1212, 8.5086, 30.205412),
    3: (18.9293, 4.2247, 49.789501),
    4: (22.8092, 1.3, 73.640166),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.063, 6.7263e-05, -9.0884e-07, 6.0995e-08, -1.4398e-09),
    11: (-4.0744, 2.2711e-05, -4.8363e-08, 4.5123e-10, -2.7423e-13),
}  # fmt: skip


def rows(d4, d10, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (-35.8631, 1.0, 1.8061),  # 1
        (-68.7903, 0.1, None),
        (36.6795, 2.2, 1.48749),
        (-58.0225, d4, None),
        (INF, 3.0, None),  # 5
        (-13.6114, 2.55, 1.48749),
        (33.2098, 0.1, None),
        (14.3999, 3.0, 1.8045),
        (8.1914, 3.3, 1.60602),
        (-15.4342, d10, None),  # 10
        (-55.7284, 2.0, 1.82027),
        (-43.9229, 4.0, None),
        (-15.5603, 1.0, 1.618),
        (671.4646, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6108137A/example-9")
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
