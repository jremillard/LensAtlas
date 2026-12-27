"""US11668898B2/embodiment-4: wide-angle lens, 5 elements, 2.73 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.73 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.042, None),  # 1: stop
    (2.206, 0.485, (1.545, 56.1)),
    (-28.184, 0.234, None),
    (-4.826, 0.766, (1.545, 56.1)),
    (-1.182, -0.487, None),  # 5
    (INF, 0.63, None),
    (-0.583, 0.315, (1.669, 19.5)),
    (-1.099, 0.048, None),
    (1.551, 0.35, (1.566, 37.4)),
    (2.883, 0.277, None),  # 10
    (1.115, 0.478, (1.545, 56.1)),
    (0.876, 0.6, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.293, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.58335, -6.2507e-02, -6.695e-02, 2.2745e-02, -3.8237e-01, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (90.0, -1.6773e-01, -1.6238e-01, -2.172e-01, 5.1828e-02, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (7.5655, -2.032e-01, -2.3095e-01, 8.9386e-02, -9.09e-01, 9.0873e-01, 0.0, 0.0, 0.0, 0.0),
    5: (-1.5803, 7.9956e-02, -1.474e+00, 2.7905e+00, -1.2379e-01, -5.9394e+00, 6.7769e+00, -2.309e+00, 0.0, 0.0),
    7: (-0.95914, 1.0191e+00, -4.3415e+00, 1.2321e+01, -2.0536e+01, 2.1565e+01, -1.5917e+01, 8.3483e+00, -2.202e+00, 0.0),
    8: (-0.86279, 2.3206e-01, -1.0179e+00, 2.9252e+00, -4.962e+00, 5.1765e+00, -3.2719e+00, 1.1539e+00, -1.7195e-01, 0.0),
    9: (-0.7167, -2.4947e-01, 6.3836e-01, -1.1085e+00, 1.1626e+00, -8.6847e-01, 4.6074e-01, -1.6123e-01, 3.2431e-02, -2.7777e-03),
    10: (0.48878, -8.0232e-02, 4.7892e-01, -8.2306e-01, 6.7364e-01, -3.2594e-01, 9.7613e-02, -1.7701e-02, 1.7767e-03, -7.568e-05),
    11: (-0.99298, -5.1139e-01, 2.9731e-01, -1.8246e-01, 9.8882e-02, -3.5455e-02, 7.8587e-03, -1.0448e-03, 7.6719e-05, -2.3988e-06),
    12: (-1.5902, -3.7764e-01, 2.7463e-01, -1.5351e-01, 6.2519e-02, -1.7523e-02, 3.2457e-03, -3.7789e-04, 2.4983e-05, -7.1326e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11668898B2/embodiment-4")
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
