"""Zoom lens, 7 elements, 29 to 77.5 mm, f/4.17 to 11.14. Optiland 0.7.1.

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
    1: (10.9868, 8.1519),
    2: (2.1856, 54.4143),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (-0.08526521, -4.176057886565e-05, 3.222316115856e-07, -5.990036891049e-09, 2.499524715945e-11),
}  # fmt: skip


def rows(d9, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (11.897, 1.45, 1.67369),  # 1
        (19.28079, 1.1186, None),
        (-16.24711, 2.75, 1.835),
        (8.65286, 0.0248, None),
        (8.65286, 3.2, 1.497),  # 5
        (-14.82913, 1.9, None),
        (25.29299, 3.2, 1.56772),
        (-13.63071, 0.8, None),
        (INF, d9, None),
        (-57.11338, 2.75, 1.78278),  # 10
        (-15.84022, 1.9238, None),
        (-11.72657, 0.8, 1.85),
        (-25.74903, 1.3969, None),
        (-14.46646, 0.8, 1.835),
        (-156.19748, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5986821A/embodiment-5")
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
