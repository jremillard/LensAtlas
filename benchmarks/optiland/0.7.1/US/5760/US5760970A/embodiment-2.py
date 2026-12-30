"""Zoom lens, 6 elements, 39.13 to 126.1 mm, f/4.8 to 11.4. Optiland 0.7.1.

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

POSITIONS = {  # d4, d9, d13
    1: (3.401, 16.849, 8.494327),
    2: (11.758, 8.3, 33.519505),
    3: (19.1, 2.369, 81.947231),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.18721, -2.67508e-06, -6.50922e-08, 1.00554e-09, -8.99805e-12),
    7: (-1.56799, 3.88112e-06, 1.93598e-06, -8.97733e-08, 1.97324e-09),
    9: (-0.21662, 4.48209e-05, -1.50008e-06, 8.36167e-08, -1.75611e-09),
    11: (-0.47082, -4.74154e-05, 9.81856e-08, -1.02926e-09, 2.68839e-12),
}  # fmt: skip


def rows(d4, d9, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (23.477, 4.791, 1.84666),  # 1
        (16.816, 0.1, None),
        (11.778, 2.798, 1.51742),
        (19.072, d4, None),
        (INF, 1.651, None),  # 5
        (-10.603, 2.918, 1.834),
        (-18.567, 0.1, None),
        (37.709, 3.219, 1.48749),
        (-11.305, d9, None),
        (-24.515, 3.563, 1.68893),  # 10
        (-17.381, 0.8, None),
        (-14.662, 1.6, 1.62041),
        (167.789, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5760970A/embodiment-2")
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
