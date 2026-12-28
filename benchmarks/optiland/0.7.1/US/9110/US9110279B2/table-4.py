"""US9110279B2/table-4: miniature camera lens, 6 elements, 4.25 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.25 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.555, 0.534, (1.535, 56.3)),  # 1
    (-13.417, 0.011, None),
    (INF, 0.12, None),  # 3: stop
    (-13.101, 0.328, (1.634, 23.8)),
    (3.396, 0.34, None),  # 5
    (9.544, 0.27, (1.634, 23.8)),
    (10.51, 0.355, None),
    (-2.747, 0.477, (1.535, 56.3)),
    (-1.611, 0.137, None),
    (-5.0, 0.452, (1.544, 55.9)),  # 10
    (-2.25, 0.485, None),
    (-2.894, 0.497, (1.535, 56.3)),
    (2.972, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.253, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-7.0269, 2.3045e-01, -2.0192e-01, 1.8187e-01, -8.9811e-02, 3.6137e-03, -2.0742e-02),
    2: (-50.0, 3.5683e-03, 5.7468e-02, -1.9682e-01, 3.8511e-01, -5.6529e-01, 3.206e-01),
    4: (-29.124, 2.4945e-04, 7.5135e-02, 2.2311e-01, -1.0121e+00, 1.4225e+00, -6.99e-01),
    5: (-18.905, 7.7182e-03, 1.2372e-01, 2.845e-02, -2.9303e-01, 4.5837e-01, -1.1412e-01),
    6: (-1.0, -2.6138e-01, -8.0617e-02, 3.3398e-01, -4.5841e-01, 3.4949e-01, 0.0),
    7: (50.0, -1.7831e-01, -4.5225e-02, 1.3308e-01, -6.1735e-02, 1.2068e-02, 0.0),
    8: (3.9837, 5.1218e-02, 8.1377e-02, -1.9865e-01, 2.9128e-01, -1.8652e-01, 4.6043e-02),
    9: (-0.74096, 2.164e-02, 7.3967e-03, 1.967e-03, 2.4672e-03, 0.0, 0.0),
    10: (6.3639, -1.7192e-02, -1.6715e-02, -3.8852e-03, 4.2326e-03, 0.0, 0.0),
    11: (-18.034, -1.3679e-01, 1.4545e-01, -1.3807e-01, 6.8686e-02, -1.4829e-02, 1.0371e-03),
    12: (-0.76525, -1.8036e-02, -2.5829e-02, 1.2258e-02, -7.2597e-04, -1.2306e-04, -5.336e-07),
    13: (-4.1731, -7.9447e-02, 2.2245e-02, -7.0744e-03, 1.5907e-03, -2.2217e-04, 1.386e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9110279B2/table-4")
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
