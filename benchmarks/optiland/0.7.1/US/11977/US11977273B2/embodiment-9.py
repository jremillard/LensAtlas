"""US11977273B2/embodiment-9: miniature camera lens, 3 elements, 1.3 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 1.3 / 2.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.058, None),  # 1: stop
    (0.52, 0.227, (1.544, 56)),
    (1.38, 0.202, None),
    (-0.494, 0.203, (1.544, 56)),
    (-0.466, 0.027, None),  # 5
    (0.701, 0.17, (1.643, 22.5)),
    (0.553, 0.065, None),
    (INF, 0.145, (1.517, 64.2)),
    (INF, 0.232, None),
    (INF, 0.4, (1.517, 64.2)),  # 10
    (INF, 0.059, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.19206, 1.416e+00, -6.3755e+01, 2.4044e+03, -4.7476e+04, 5.1994e+05, -2.9397e+06, 6.7618e+06),
    3: (11.7, -2.4424e-02, 8.1015e+00, -2.7674e+02, 3.2535e+03, -9.4937e+03, 3.466e+04, -7.276e+05),
    4: (0.16033, -3.697e+00, 2.5832e+02, -1.206e+04, 2.9945e+05, -4.0901e+06, 2.9705e+07, -8.9416e+07),
    5: (-0.4342, -1.6482e+01, 5.0237e+02, -9.4165e+03, 1.1481e+05, -8.5777e+05, 3.6123e+06, -6.4537e+06),
    6: (-44.286, -8.0384e+00, 1.2245e+02, -1.3668e+03, 9.7879e+03, -4.3362e+04, 1.0454e+05, -1.0257e+05),
    7: (-4.3572, -7.2572e+00, 6.5552e+01, -4.2117e+02, 1.7034e+03, -4.165e+03, 5.4785e+03, -2.9413e+03),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11977273B2/embodiment-9")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        number = first + i - 1  # in the lens
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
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
            is_stop=i == stop,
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


lens = build(ROWS, EPD)
out = {"f": value(lens.paraxial.f2())}
# From surface 7, the last one with power.
out["bf"] = paraxial_focus(lens) + sum(thickness for _, thickness, _ in ROWS[6:-1])
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
