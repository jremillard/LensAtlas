"""US8335043B2/table-19: miniature camera lens, 6 elements, 6.7 mm, f/2.84. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 6.7 / 2.84

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.838587, 0.7, (1.535, 56.3)),  # 1
    (2.663434, 0.806, None),
    (-16.65239, 1.012, (1.633, 23.4)),
    (-15.192421, 0.14, None),
    (-12.111144, 0.706, (1.544, 55.9)),  # 5
    (-11.921201, 0.105, None),
    (INF, 0.1, None),  # 7: stop
    (4.712874, 1.767, (1.729, 54.5)),
    (-3.453824, 0.365, None),
    (-5.177268, 0.6, (1.65, 21.4)),  # 10
    (18.986818, 1.104, None),
    (-50.410052, 0.595, (1.583, 30.2)),
    (2.331169, 0.4, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.4, None),  # 15
    (INF, 0.55, (1.517, 64.2)),
    (INF, 0.315, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-1.35373, -2.75432e-02, 2.85272e-03, 2.74233e-04, -5.41092e-05, 0.0),
    2: (-6.63535, -8.88114e-04, 1.72694e-03, 9.87214e-04, 1.33266e-05, 0.0),
    3: (-10.2082, -7.30265e-03, 2.73054e-03, -1.7574e-03, 3.50318e-04, 0.0),
    4: (-58.8742, 6.10943e-03, 5.80227e-04, 5.72425e-04, 9.95481e-05, 0.0),
    5: (46.4939, 3.19333e-02, 8.35676e-03, 2.75171e-04, 1.31674e-04, 0.0),
    6: (-16.1518, 1.30427e-02, 8.34472e-03, -2.88163e-03, 1.25303e-03, 0.0),
    10: (2.51689, -1.25649e-02, -4.40755e-03, 1.14362e-03, -1.07967e-04, 0.0),
    11: (66.7075, -1.00667e-02, 8.92414e-04, -3.69909e-04, 1.53785e-05, 0.0),
    12: (-3.33166, -8.5369e-02, 1.36916e-02, 2.86562e-04, -4.06935e-05, -7.42327e-06),
    13: (-100.0, -6.36699e-02, 2.05543e-03, 4.05868e-04, 4.95095e-05, 5.46303e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8335043B2/table-19")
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
