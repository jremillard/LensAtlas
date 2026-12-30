"""Camera lens, 7 elements. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.091  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    14: (-0.690747, -0.0019479, 0.000254, -3.13e-05),
    15: (-66.635719, -0.0020887, 0.0006922, -5.23e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (16.53, 1.65, 1.773),  # 1
    (5.812, 3.116, None),
    (19.6, 1.057, 1.744),
    (3.274, 4.051, None),
    (-5.482, 2.7, 1.593),  # 5
    (-8.819, 0.204, None),
    (6.653, 2.7, 1.808),
    (-19.0, 0.607, None),
    (INF, 0.0, None),
    (6.319, 1.617, 1.744),  # 10
    (-3.952, 0.0, None),
    (-3.952, 0.7, 1.986),
    (10.239, 1.251, None),
    (5.267, 1.828, 1.583),
    (-11.497, -0.087, None),  # 15
    (INF, 0.4, 1.517),
    (INF, 1.5, None),
    (INF, 0.4, 1.517),
    (INF, 1.29, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US12461338B2/table-5")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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
out["bf"] = focus(lens)
radius, thickness, index = ROWS[0]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[1][0], 0.0, None)], first=1))
radius, thickness, index = ROWS[2]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[3][0], 0.0, None)], first=3))
radius, thickness, index = ROWS[4]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[5][0], 0.0, None)], first=5))
radius, thickness, index = ROWS[11]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[12][0], 0.0, None)], first=12))
print(json.dumps(out))
