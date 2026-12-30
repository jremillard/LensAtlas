"""Zoom lens for a compact camera, 7 elements, 39 to 136 mm, f/4.34 to 11.01. Optiland 0.7.1.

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
    1: (1.5, 17.927, 8.0829),
    2: (12.1119, 8.4813, 30.8947),
    3: (19.6406, 4.1993, 50.1885),
    4: (23.378, 1.3, 74.3211),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (-0.0788, 6.0564e-05, 4.7708e-08, 4.1234e-09, -3.9596e-10),
    11: (-10.0, 1.7812e-05, -6.2297e-08, 6.9236e-10, -7.0894e-13),
}  # fmt: skip


def rows(d4, d10, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (-32.6598, 1.0, 1.8061),  # 1
        (-59.9918, 0.1, None),
        (39.5881, 2.3, 1.48749),
        (-49.8392, d4, None),
        (INF, 2.5, None),  # 5
        (-13.1469, 2.0, 1.48749),
        (34.1057, 0.1, None),
        (14.5238, 3.0, 1.8045),
        (8.2641, 3.2, 1.60602),
        (-14.8825, d10, None),  # 10
        (-48.5641, 2.0, 1.82027),
        (-36.6651, 3.8, None),
        (-14.9764, 1.0, 1.62041),
        (635.3229, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6108137A/example-8")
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
