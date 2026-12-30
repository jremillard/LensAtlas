"""Zoom lens, 7 elements, 39.25 to 124.95 mm, f/3.5 to 11.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d14
    1: (15.5, 9.51),
    2: (9.5, 28.89),
    3: (4.5, 80.3),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (4.16025, -0.00012216, -8.9406e-07, 9.4966e-10, -1.2275e-10),
    9: (-18.87734, 0.00010805, 2.8167e-06, -7.3905e-08, 2.8109e-10),
    10: (-6580.924, 0.0001751, -2.2087e-06, 1.0913e-08, -2.8647e-10),
}  # fmt: skip


def rows(d8, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (-13.309, 1.1, 1.62041),  # 1
        (-21.895, 0.5, None),
        (44.218, 2.0, 1.49023),
        (-65.081, 0.85, None),
        (75.255, 0.86, 1.883),  # 5
        (16.068, 0.19, None),
        (14.904, 5.0, 1.48749),
        (-11.725, d8, None),
        (-36.855, 1.3, 1.49023),
        (189.549, 0.3, None),  # 10
        (34.684, 3.2, 1.5927),
        (-51.099, 3.6, None),
        (-10.743, 1.3, 1.713),
        (-101.739, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5825557A/table-1")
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
