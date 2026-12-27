"""US8488259B2/embodiment-7: miniature camera lens, 5 elements, 3.7 mm, f/2.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.7 / 2.25

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.53135, 0.559, (1.544, 55.9)),  # 1
    (25.8866, 0.004, None),
    (INF, 0.057, None),  # 3: stop
    (-100.0, 0.23, (1.64, 23.3)),
    (5.52, 0.174, None),  # 5
    (INF, 0.319, None),
    (-10.1774, 0.367, (1.64, 23.3)),
    (11.9494, -0.132, None),
    (INF, 0.291, None),
    (-3.5071, 0.975, (1.544, 55.9)),  # 10
    (-0.74518, -0.776, None),
    (INF, 0.49, None),
    (INF, 0.39, None),
    (-17.0981, 0.546, (1.535, 56.3)),
    (0.96343, 0.7, None),  # 15
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.481, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-6.47745, 2.19345e-01, -1.96197e-01, 1.84797e-01, -1.99344e-01, 9.27057e-02, -4.4918e-02),
    2: (90.0, -6.6734e-02, 4.80483e-03, -1.84225e-02, -6.03488e-02, 2.24736e-01, -2.05938e-01),
    4: (90.0, -1.4191e-02, 4.02661e-02, 2.81143e-01, -5.57615e-01, 6.69383e-01, -2.88256e-01),
    5: (8.33765, 2.23247e-02, 5.41823e-02, 2.07552e-01, -4.0476e-01, 5.02901e-01, -1.11149e-01),
    7: (11.0378, -2.17124e-01, -2.6226e-01, 6.13446e-01, -9.80478e-01, 6.14746e-01, 0.0),
    8: (-29.8595, -1.47541e-01, -2.83837e-02, 6.67102e-02, -2.1426e-02, 4.48859e-03, 0.0),
    10: (5.63325, -3.60539e-02, 9.22171e-02, -1.76507e-01, 2.43177e-01, -1.43132e-01, 3.13783e-02),
    11: (-3.15342, -1.80446e-01, 1.36599e-01, -1.1075e-01, 5.66854e-02, -1.25499e-02, 1.16121e-03),
    14: (31.4405, -1.2569e-02, -2.36257e-02, 9.80499e-03, -6.97103e-04, -1.35387e-04, 1.66192e-05),
    15: (-7.38948, -5.42532e-02, 1.73468e-02, -5.9991e-03, 1.32391e-03, -1.56745e-04, 7.65567e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 7, 4: 10, 5: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8488259B2/embodiment-7")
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
