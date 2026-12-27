"""US7911706B2/example-3: zoom lens, 12 elements, 4.76 to 16.83 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, d8, d13, d19, d24, d28; F/4 is assumed, no result depends on it
    1: (4.76, 4.0, 1.2203, 8.1217, 6.7033, 5.8354, 0.605403),
    2: (10.895, 4.0, 6.3686, 2.9734, 3.1869, 9.3517, 0.607223),
    3: (16.83, 4.0, 8.2935, 1.0485, 1.1, 11.4386, 0.609162),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-4.5829, 3.1195e-05, -6.5188e-07, 8.6095e-10, 4.2745e-11),
    10: (-10.0, 1.3893e-03, -3.2887e-05, -2.9925e-07, 1.1579e-07),
    15: (-0.8033, 5.0256e-05, 6.1634e-06, 2.2998e-06, -1.2189e-07),
    21: (-0.3102, 3.7981e-04, 7.2724e-06, -9.6564e-08, -5.0538e-09),
}  # fmt: skip


def rows(d8, d13, d19, d24, d28):
    """Surfaces 1 to 28: radius, thickness, (index, Abbe number)."""
    return [
        (18.6003, 0.8, (1.94594, 17.98)),  # 1
        (9.1299, 1.95, None),
        (20.0061, 0.8, (1.94594, 17.98)),
        (12.2378, 1.95, None),
        (INF, 10.0, (1.834, 37.16)),  # 5
        (INF, 0.3, None),
        (17.6318, 2.59, (1.77377, 47.17)),
        (-17.0143, d8, None),
        (-95.1601, 0.8, (1.85135, 40.1)),
        (9.6243, 1.05, None),  # 10
        (-18.7968, 0.8, (1.816, 46.62)),
        (7.0462, 1.31, (1.94594, 17.98)),
        (49.4372, d13, None),
        (INF, 0.5, None),  # 14: stop
        (5.7357, 1.66, (1.58913, 61.25)),  # 15
        (-13.841, 0.2, None),
        (27.9825, 1.85, (1.6516, 58.55)),
        (-4.2034, 0.8, (1.83481, 42.71)),
        (7.6543, d19, None),
        (11.0138, 2.15, (1.60602, 57.44)),  # 20
        (-11.6568, 0.2, None),
        (6.7719, 2.05, (1.497, 81.54)),
        (43.7568, 0.8, (1.92286, 20.88)),
        (6.2063, d24, None),
        (INF, 0.55, (1.54437, 70.51)),  # 25
        (INF, 0.4, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, d28, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7911706B2/example-3")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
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
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == STOP,
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
print(json.dumps(out))
