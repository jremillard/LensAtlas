"""US10228545B2/embodiment-6: miniature camera lens, 6 elements, 8.484 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 8.484 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -1.14, None),  # 1: stop
    (3.65012266, 1.555, (1.565, 58)),
    (20.8685381, 0.05, None),
    (4.187246655, 0.314, (1.661, 20.4)),
    (2.934673446, 1.024, None),  # 5
    (3.097601987, 0.357, (1.583, 30.3)),
    (2.701048347, 0.759, None),
    (18.46630343, 0.78, (1.565, 54.5)),
    (-31.31064968, 0.899, None),
    (35.88825509, 1.185, (1.583, 30.3)),  # 10
    (-2.520242812, 0.271, None),
    (-4.737986871, 0.636, (1.583, 30.3)),
    (3.469274969, 0.1, None),
    (INF, 0.2, (1.517, 64.13)),
    (INF, 1.862, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.2627795, -7.197317e-04, -7.786464e-05, -3.625656e-06, -5.344655e-07),
    3: (16.85975, -4.342074e-03, 6.59982e-04, -4.612327e-05, 1.557856e-06),
    4: (-0.4423364, -1.328783e-02, 1.007775e-03, 7.625855e-05, -1.457463e-05),
    5: (0.07873066, -1.305343e-02, 7.594177e-04, 1.064036e-04, -1.518416e-05),
    6: (-1.04976, -2.033504e-02, 3.01657e-04, -4.751432e-05, 7.277399e-06),
    7: (-0.8428185, -2.165834e-02, 3.452344e-04, 1.888038e-05, -1.473635e-05),
    8: (-32.351, -3.681099e-03, 2.360723e-04, 7.02418e-05, -2.333447e-05),
    9: (28.14408, -9.456561e-03, -1.040218e-04, 7.485772e-05, -6.300304e-06),
    10: (20.20456, -1.819474e-03, -4.662746e-04, -1.543991e-04, 6.640547e-07),
    11: (-7.79083, 4.635777e-03, -1.158083e-03, -7.048656e-05, 5.35699e-06),
    12: (-23.1718, -1.203673e-02, -1.080866e-03, 2.407731e-04, -1.39121e-05),
    13: (-16.02265, -1.205329e-02, 7.056621e-04, -2.963804e-05, 1.359608e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10228545B2/embodiment-6")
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
