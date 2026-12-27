"""US12809137B2/example-12: zoom lens, 12 elements, 12.36 to 28.42 mm, f/4.12 to 6.76. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, d6, d18, d20, d22
    1: (12.36, 4.12, 19.01, 1.29, 4.89, 18.16),
    2: (17.48, 5.02, 10.52, 2.14, 10.34, 19.09),
    3: (28.42, 6.76, 1.55, 3.45, 14.96, 28.35),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 7.3832725e-05, -1.6016039e-07, 2.3350858e-09, 0.0),
    4: (0.0, -3.4777524e-05, 2.0864297e-07, -1.3147514e-08, 1.2037335e-10),
    5: (0.0, -2.9653522e-04, -7.7688148e-07, -6.4926116e-09, 1.0794603e-10),
    6: (0.0, -3.0391279e-04, -4.9976964e-07, 1.0218913e-08, -2.2298397e-11),
    7: (0.0, -3.6669886e-05, 3.2617785e-07, -6.2280553e-09, 4.1526666e-10),
    8: (0.0, -3.2797319e-05, 5.0050357e-07, -1.2096583e-08, 4.5940436e-10),
    18: (0.0, 1.3752563e-04, 3.5325374e-07, -2.0783381e-08, 1.9541e-10),
}  # fmt: skip


def rows(d6, d18, d20, d22):
    """Surfaces 1 to 22: radius, thickness, (index, Abbe number)."""
    return [
        (60.2744, 0.9998, (1.48749, 70.24)),  # 1
        (12.5181, 4.7818, None),
        (67.4008, 1.3431, (1.53409, 55.87)),
        (10.1077, 5.4298, None),
        (24.959, 2.9265, (1.66121, 20.35)),  # 5
        (29.5738, d6, None),
        (33.432, 1.4759, (1.53409, 55.87)),
        (-36.7163, 11.4232, None),
        (INF, 0.78, None),  # 9: stop
        (23.124, 1.6283, (1.43875, 94.66)),  # 10
        (-95.0148, 0.1, None),
        (15.556, 3.5092, (1.43875, 94.66)),
        (-7.9835, 0.6146, (1.883, 39.22)),
        (23.8173, 3.2011, (1.64769, 33.79)),
        (-9.5009, 0.0498, None),  # 15
        (101.0289, 0.6098, (1.52841, 76.45)),
        (19.6123, 1.7449, (1.60342, 38.03)),
        (-50.9593, d18, None),
        (-46.3738, 0.4641, (2.001, 29.14)),
        (14.9109, d20, None),  # 20
        (-20.3593, 2.181, (1.48749, 70.24)),
        (-12.5785, d22, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US12809137B2/example-12")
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
