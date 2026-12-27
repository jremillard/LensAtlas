"""US10757317B2/table-6: zoom lens, 33 elements, 21.332 to 940.733 mm, f/3.64 to 5.61. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 31

POSITIONS = {  # focal length, F-number, d10, d20, d22, d30
    1: (21.332, 3.64, 3.654, 291.03, 2.632, 3.068),
    2: (940.733, 5.61, 180.163, 2.597, 4.896, 112.728),
}

ASPHERES = {  # surface: K, A4, A6, ... A20
    11: (5.1978006, -1.4915224e-07, 6.4823635e-11, -1.4735762e-13, -1.2440471e-15, 9.0152752e-18, -2.4652806e-20, 3.3978454e-23, -2.3538397e-26, 6.5264371e-30),
    22: (-0.00188165, 5.2907831e-08, -1.2351694e-11, 4.2763545e-14, 2.6149052e-16, -1.0586326e-18, 1.7623072e-21, -1.5490002e-24, 7.0354666e-28, -1.2972263e-31),
    26: (-0.17680741, -4.0509607e-07, -2.9429381e-11, 7.2126869e-14, 5.3108646e-17, -3.8103995e-19, 5.5043668e-22, -3.3967084e-25, 7.5128598e-29, 2.3843894e-33),
}  # fmt: skip


def rows(d10, d20, d22, d30):
    """Surfaces 1 to 63: radius, thickness, (index, Abbe number)."""
    return [
        (955.81543, 4.4, (1.834, 37.21)),  # 1
        (302.2587, 3.644, None),
        (297.42207, 23.792, (1.43387, 95.18)),
        (-722.93744, 22.015, None),
        (296.36518, 14.584, (1.43387, 95.18)),  # 5
        (INF, 0.12, None),
        (476.1692, 12.551, (1.43387, 95.18)),
        (INF, 2.75, None),
        (171.21493, 11.514, (1.43875, 94.94)),
        (322.66349, d10, None),  # 10
        (1060.94223, 2.0, (2.00069, 25.46)),
        (64.68717, 8.453, None),
        (-163.08241, 1.5, (1.788, 47.37)),
        (118.42396, 6.286, None),
        (-103.99855, 1.512, (1.734, 51.47)),  # 15
        (129.96228, 4.079, (1.89286, 20.36)),
        (1710.87635, 0.12, None),
        (181.47743, 10.158, (1.80518, 25.42)),
        (-56.50189, 1.61, (1.804, 46.53)),
        (-477.82923, d20, None),  # 20
        (212.18454, 6.985, (1.437, 95.1)),
        (-213.88627, d22, None),
        (122.76002, 8.725, (1.437, 95.1)),
        (-213.35733, 1.885, (1.5927, 35.31)),
        (431.03082, 14.389, None),  # 25
        (181.89382, 6.303, (1.437, 95.1)),
        (-418.50132, 0.179, None),
        (620.24327, 1.875, (1.84666, 23.78)),
        (276.42951, 8.433, (1.437, 95.1)),
        (-118.94996, d30, None),  # 30
        (INF, 4.338, None),  # 31: stop
        (-472.78842, 0.875, (1.59522, 67.73)),
        (37.79609, 0.12, None),
        (37.07247, 3.277, (1.84139, 24.56)),
        (69.41856, 4.015, None),  # 35
        (-82.56395, 0.875, (1.56732, 42.82)),
        (905.88105, 7.15, None),
        (81.06106, 4.625, (1.8485, 43.79)),
        (-91.50242, 1.21, (1.84666, 23.78)),
        (1357.94546, 3.051, None),  # 40
        (-180.58186, 4.618, (1.7552, 27.51)),
        (52.39094, 6.567, (1.56883, 56.04)),
        (-56.63778, 0.875, None),
        (246.32872, 5.347, (1.84666, 23.78)),
        (-37.99381, 1.01, (1.741, 52.64)),  # 45
        (87.06766, 5.847, None),
        (-35.99464, 1.0, (1.816, 46.62)),
        (-66.09774, 16.458, None),
        (562.41538, 19.985, (1.56883, 56.36)),
        (-92.64291, 1.19, None),  # 50
        (88.31713, 11.717, (1.56883, 56.36)),
        (-56.75558, 0.875, (1.91082, 35.25)),
        (101.81604, 0.976, None),
        (91.40555, 5.878, (1.43875, 94.66)),
        (-54.68374, 0.969, None),  # 55
        (152.37116, 5.561, (1.6727, 32.1)),
        (-44.6898, 0.875, (1.90366, 31.31)),
        (1213.00724, 0.25, None),
        (INF, 1.0, (1.51633, 64.14)),
        (INF, 0.0, None),  # 60
        (INF, 63.0, (1.60863, 46.6)),
        (INF, 8.5, (1.51633, 64.14)),
        (INF, 31.207, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US10757317B2/table-6")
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


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
print(json.dumps(out))
