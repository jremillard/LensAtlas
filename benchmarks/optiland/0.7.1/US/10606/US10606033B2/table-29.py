"""US10606033B2/table-29: miniature camera lens, 7 elements, 2.518 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 2.518 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (57.46106742, 2.933, (1.565, 58)),  # 1
    (7.144136312, 9.59, None),
    (-81.5058405, 2.459, (1.497, 81.61)),
    (8.31193114, 4.544, None),
    (49.83082264, 7.105, (1.661, 20.4)),  # 5
    (-26.29827455, 7.073, None),
    (INF, -0.758, None),  # 7: stop
    (7.927292779, 1.66, (1.569, 56.04)),
    (-18.94808747, 2.199, None),
    (-5.084173604, 0.717, (1.661, 20.4)),  # 10
    (38.454899, 0.509, None),
    (9.427076631, 2.984, (1.565, 58)),
    (-12.53917791, 0.05, None),
    (6.654595892, 5.808, (1.565, 58)),
    (33.37864334, 1.0, None),  # 15
    (INF, 0.3, (1.517, 64.2)),
    (INF, 1.836, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-2.222275, -1.090534e-06, -3.000016e-09, 4.811053e-12, -1.919476e-15),
    2: (-0.6424766, -8.505061e-05, -1.20389e-06, 1.068873e-08, -8.819398e-11),
    5: (-49.7399, -1.602406e-04, 3.128798e-06, -4.12808e-08, 8.92512e-10),
    6: (8.158745, -3.075227e-05, 5.52774e-06, -1.018747e-07, 2.039615e-09),
    10: (-7.513252, -9.229179e-04, 7.708407e-05, -2.597611e-06, -6.247813e-09),
    11: (34.96845, 9.28606e-04, 8.410021e-06, 1.573835e-06, -7.163839e-08),
    12: (-28.51481, -3.662859e-04, 1.982948e-05, 1.257166e-07, -1.053601e-08),
    13: (-3.260594, -3.185289e-04, -9.087385e-06, 2.867497e-07, -1.264714e-08),
    14: (-0.2325107, -9.173294e-05, 2.649562e-06, -8.076566e-09, -5.504247e-12),
    15: (47.12648, 1.862068e-03, 4.399537e-06, -8.715171e-07, 7.757432e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10606033B2/table-29")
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
