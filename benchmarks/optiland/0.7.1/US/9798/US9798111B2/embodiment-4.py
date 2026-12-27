"""US9798111B2/embodiment-4: miniature camera lens, 5 elements, 4.684 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.684 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.0, None),  # 1: stop
    (INF, -0.229, None),
    (2.227945464, 0.592, (1.565, 58)),
    (5.750957203, 0.334, None),
    (-1.398076791, 0.2, (1.632, 23.4)),  # 5
    (-2.517640671, 0.05, None),
    (1.635304546, 0.518, (1.565, 58)),
    (3.580596971, 0.807, None),
    (-7.613832378, 0.358, (1.565, 58)),
    (-3.192689176, 0.759, None),  # 10
    (2.8468201, 0.553, (1.53, 55.8)),
    (1.530127437, 0.4, None),
    (INF, 0.2, (1.517, 64.13)),
    (INF, 0.889, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (-1.232782, 3.255861e-03, -4.099186e-03, -3.573271e-03, 1.400447e-03, -1.675061e-03, 2.800297e-04),
    4: (2.128054, -2.405748e-02, -3.209015e-02, 1.015094e-02, 6.377118e-03, -5.967127e-03, 1.136842e-03),
    5: (-11.95825, 3.342821e-02, -3.127519e-03, 1.426844e-02, -4.195191e-03, -3.657407e-03, 1.33882e-03),
    6: (-31.28485, 4.272929e-02, 2.771634e-02, 1.799014e-03, -1.586526e-03, -6.713441e-03, 2.316695e-03),
    7: (-10.49579, 3.959254e-02, -2.424518e-02, 5.346692e-03, -1.803348e-03, 1.391711e-03, -5.970768e-04),
    8: (2.777743, -4.515479e-02, 1.288952e-02, -1.856368e-02, 6.219327e-03, -9.279403e-04, -1.44932e-04),
    9: (21.58668, -4.161206e-03, 1.377771e-02, -5.815097e-03, 6.207399e-04, 5.047959e-04, -3.037476e-04),
    10: (-1.496856, -4.179823e-02, 3.031237e-02, -6.745533e-03, 7.035514e-04, 3.112372e-04, -1.496856e+00),
    11: (-0.1133905, -2.328204e-01, 6.77213e-02, -1.322223e-02, -5.582678e-04, 7.028594e-04, -1.133905e-01),
    12: (-5.701014, -8.643635e-02, 2.16913e-02, -3.252516e-03, -4.613532e-05, 6.904817e-05, -5.701014e+00),
}  # fmt: skip

ELEMENTS = {1: 3, 2: 5, 3: 7, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9798111B2/embodiment-4")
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


lens = build(ROWS, EPD)
out = {"f": value(lens.paraxial.f2())}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
