"""US10585267B2/example-7: zoom lens, 15 elements, 12.254 to 97.912 mm, f/4.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, d5, d11, d15, d16, d23, d26
    1: (12.254, 4.08, 0.806, 2.849, 24.113, 10.034, 2.032, 4.316),
    2: (34.013, 4.08, 14.201, 5.331, 5.566, 5.956, 8.075, 17.305),
    3: (97.912, 4.08, 45.663, 5.243, 1.5, 1.3, 12.319, 22.66),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, -2.4745e-06, 3.1413e-08, 1.0173e-10, -5.3125e-13, 0.0),
    7: (0.0, -2.552e-05, 9.3687e-08, -1.9277e-09, 1.4756e-11, 6.146e-14),
    12: (0.0, 6.2377e-06, 9.1566e-08, -2.4659e-10, 2.241e-11, -1.2615e-13),
    13: (0.0, -2.3737e-06, 1.2335e-08, 6.4067e-10, -2.0286e-12, -5.6229e-15),
    17: (0.0, -2.6905e-05, 1.2065e-08, 2.1015e-12, -6.9924e-13, 0.0),
    18: (0.0, 2.8925e-05, 5.6155e-09, 9.7905e-11, -4.7736e-13, 0.0),
    24: (0.0, -9.688e-06, 8.0805e-08, -4.4285e-10, 5.8903e-13, 3.0932e-14),
    27: (0.0, 3.9834e-05, -6.1669e-08, 7.4921e-11, -2.4185e-13, 0.0),
    28: (0.0, 4.411e-05, -8.5316e-08, 7.7466e-13, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d11, d15, d16, d23, d26):
    """Surfaces 1 to 28: radius, thickness, (index, Abbe number)."""
    return [
        (61.313, 1.802, (1.90366, 31.32)),  # 1
        (45.538, 7.5, (1.497, 81.61)),
        (316.097, 0.2, None),
        (65.79, 4.547, (1.497, 81.61)),
        (300.54, d5, None),  # 5
        (500.0, 1.2, (1.80139, 45.45)),
        (13.285, 6.278, None),
        (-37.774, 1.1, (1.883, 40.76)),
        (108.323, 0.102, None),
        (47.23, 3.242, (1.85478, 24.8)),  # 10
        (-36.014, d11, None),
        (-18.582, 0.9, (1.497, 81.61)),
        (156.84, 0.1, None),
        (244.164, 2.2, (1.762, 40.1)),
        (-100.277, d15, None),  # 15
        (INF, d16, None),  # 16: stop
        (17.723, 6.0, (1.61881, 63.85)),
        (-50.148, 0.1, None),
        (36.791, 4.526, (1.497, 81.61)),
        (-50.912, 0.1, None),  # 20
        (315.267, 0.8, (1.91082, 35.25)),
        (11.818, 6.74, (1.497, 81.61)),
        (-34.451, d23, None),
        (140.889, 0.7, (1.7432, 49.29)),
        (11.47, 2.099, (1.8081, 22.76)),  # 25
        (15.815, d26, None),
        (66.874, 5.3, (1.497, 81.61)),
        (-33.261, 15.499, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US10585267B2/example-7")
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
