"""US10585267B2/example-1: zoom lens, 15 elements, 12.248 to 97.941 mm, f/4.08. Optiland 0.7.1.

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
    1: (12.248, 4.08, 0.698, 3.421, 24.289, 7.014, 1.199, 4.087),
    2: (34.023, 4.079, 15.312, 4.544, 4.252, 6.432, 8.78, 18.733),
    3: (97.941, 4.08, 49.029, 5.786, 1.494, 1.3, 14.15, 25.473),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    6: (0.0, -1.6854e-05, 8.3232e-08, -3.1875e-11, -9.0802e-13, 1.9957e-15, 0.0),
    7: (0.0, -5.0225e-05, 3.1735e-08, -5.0265e-09, 5.7108e-11, -3.0652e-13, -2.6841e-17),
    12: (0.0, 6.6638e-06, 1.2138e-07, 5.6316e-11, 2.1816e-12, -1.3719e-14, 0.0),
    13: (0.0, -3.002e-06, 7.9065e-08, 3.7874e-10, -6.7657e-12, 2.3501e-14, 0.0),
    17: (0.0, -2.1332e-05, 1.4721e-08, -1.8141e-11, -5.0158e-13, 0.0, 0.0),
    18: (0.0, 2.1144e-05, 1.1598e-08, -1.5959e-12, -2.1225e-13, 0.0, 0.0),
    23: (0.0, 1.5928e-05, -1.0153e-07, 1.1981e-09, -9.0212e-12, 0.0, 0.0),
    24: (0.0, 5.7945e-06, -8.8986e-08, 2.196e-09, -2.7714e-11, 1.496e-13, 0.0),
    27: (0.0, 1.4634e-05, -6.0903e-08, 1.9294e-10, -9.3934e-13, 0.0, 0.0),
    28: (0.0, 2.6675e-05, -9.9698e-08, 2.6437e-10, -1.0087e-12, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d11, d15, d16, d23, d26):
    """Surfaces 1 to 28: radius, thickness, (index, Abbe number)."""
    return [
        (72.495, 1.8, (1.90366, 31.32)),  # 1
        (51.847, 7.804, (1.497, 81.61)),
        (339.472, 0.105, None),
        (58.791, 5.576, (1.497, 81.61)),
        (241.314, d5, None),  # 5
        (124.653, 1.2, (1.80139, 45.45)),
        (12.17, 7.241, None),
        (-41.559, 2.815, (1.883, 40.76)),
        (162.763, 1.169, None),
        (45.322, 4.147, (1.85478, 24.8)),  # 10
        (-41.919, d11, None),
        (-18.359, 0.9, (1.497, 81.61)),
        (-818.263, 0.1, None),
        (766.479, 2.2, (1.8, 29.84)),
        (5287.051, d15, None),  # 15
        (INF, d16, None),  # 16: stop
        (18.905, 6.672, (1.61881, 63.85)),
        (-45.517, 0.108, None),
        (28.606, 4.667, (1.53775, 74.7)),
        (-76.761, 0.281, None),  # 20
        (-183.586, 0.8, (1.90043, 37.37)),
        (11.937, 7.839, (1.497, 81.61)),
        (-26.429, d23, None),
        (-110.258, 0.8, (1.80139, 45.45)),
        (15.497, 2.0, (1.8081, 22.76)),  # 25
        (24.021, d26, None),
        (45.892, 8.5, (1.497, 81.61)),
        (-36.731, 17.802, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US10585267B2/example-1")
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
