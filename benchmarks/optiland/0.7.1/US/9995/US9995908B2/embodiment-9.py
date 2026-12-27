"""US9995908B2/embodiment-9: miniature camera lens, 4 elements, 3.43 mm, f/2.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.43 / 2.06

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.174, None),  # 1: stop
    (1.512, 0.578, (1.544, 55.9)),
    (8.202, 0.034, None),
    (INF, 0.339, None),
    (-1.497, 0.379, (1.671, 19.5)),  # 5
    (-2.333, 0.049, None),
    (1.793, 0.288, (1.544, 55.9)),
    (2.495, 0.77, None),
    (1.275, 0.483, (1.544, 55.9)),
    (1.019, 0.5, None),  # 10
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.494, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.5225, 9.9771e-04, 1.3661e-01, -3.6046e-01, 1.4226e-01, 2.6074e-01, -3.3025e-01, 0.0),
    3: (87.762, -9.2092e-02, -4.482e-01, 1.9236e+00, -5.8025e+00, 7.978e+00, -4.131e+00, 0.0),
    5: (-23.853, -5.8469e-01, 1.0934e+00, -2.0997e+00, 3.1859e+00, -1.926e+00, 1.8371e-01, 0.0),
    6: (-62.902, -2.2e-01, -2.6864e-01, 1.8015e+00, -3.1874e+00, 3.0685e+00, -1.1607e+00, 0.0),
    7: (-0.97544, -1.0476e-01, 3.4464e-02, -2.0679e-02, 1.5455e-02, -6.6262e-03, 1.4066e-03, -1.1754e-04),
    8: (-83.311, 1.8939e-01, -2.156e-01, 1.3492e-01, -4.991e-02, 1.0726e-02, -1.2378e-03, 5.8247e-05),
    9: (-2.3223, -3.1905e-01, 1.8909e-01, -1.1037e-01, 4.9041e-02, -1.2545e-02, 1.6511e-03, -8.7582e-05),
    10: (-2.6509, -2.2906e-01, 1.4703e-01, -7.4341e-02, 2.3913e-02, -4.5978e-03, 4.8556e-04, -2.155e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 9}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9995908B2/embodiment-9")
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
