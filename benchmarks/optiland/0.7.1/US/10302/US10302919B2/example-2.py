"""Wide angle lens for cameras without mirror, 7.804 mm, f/2.06, 110 degrees. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.39  # no value depends on it

POSITIONS = {  # object distance, d10, d23, d25
    1: (INF, 2.349, 11.5108, 1.0),
    2: (501.3, 2.2338, 11.635, 1.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-0.1652, -0.000365975, -6.8043e-08, 1.73728e-08, -2.4912e-10, 5.47675e-13),
    4: (-0.6213, -0.000495499, -5.51814e-06, 9.22181e-08, -1.30623e-09, 2.57756e-12),
    22: (-0.3809, 0.000876468, 1.66733e-05, -4.72333e-07, 4.40672e-09, 0.0),
    23: (-4.2074, -0.000230126, 3.2626e-05, -6.93548e-07, 6.56674e-09, -2.56663e-11),
}  # fmt: skip


def rows(d10, d23, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (20.7512, 1.0, 1.72916),  # 1
        (10.1708, 2.9515, None),
        (10.1026, 1.2, 1.8061),
        (5.7487, 2.1752, None),
        (17.0, 1.0, 1.84666),  # 5
        (10.0437, 5.4933, None),
        (37.5129, 4.0, 1.91082),
        (-22.4563, 1.0, 1.497),
        (11.6151, 3.5, 1.62004),
        (-34.0002, d10, None),  # 10
        (INF, 1.0, None),
        (INF, 2.0, 1.58144),
        (-15.7664, 0.5, None),
        (-17.4668, 0.9, 1.8061),
        (17.4668, 0.15, None),  # 15
        (9.2486, 0.95, 1.90366),
        (6.5, 6.0, 1.497),
        (-6.5, 1.0, 1.83481),
        (-12.8414, 0.15, None),
        (22.6687, 4.3, 1.497),  # 20
        (-11.3732, 2.3839, None),
        (-6.2568, 1.5, 1.58313),
        (-7.6026, d23, None),
        (INF, 2.0, 1.5168),
        (INF, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10302919B2/example-2")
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
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["image_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_2"] = focus(lens)
out["ratio"] = None  # this program cannot calculate it
print(json.dumps(out))
