"""US10073249B2/embodiment-11: miniature camera lens, 6 elements, 3.88 mm, f/2.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.88 / 2.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (7.803, 0.495, (1.535, 56.3)),  # 1
    (-139.86, 0.05, None),
    (INF, 0.05, None),  # 3: stop
    (2.346, 0.283, (1.65, 21.4)),
    (2.347, 0.283, None),  # 5
    (1.624, 0.244, (1.535, 55.8)),
    (1.607, 0.381, None),
    (8.351, 0.885, (1.535, 55.8)),
    (-2.441, 0.085, None),
    (-1.135, 0.522, (1.639, 23.3)),  # 10
    (-1.296, 0.05, None),
    (1.565, 0.681, (1.535, 55.8)),
    (0.984, 0.8, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.848, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (3.0897, -3.0217e-03, -5.6093e-03, -2.9664e-04, -5.2981e-04, -1.0295e-03, 0.0, 0.0),
    2: (-30.0, -4.7732e-02, 5.1736e-03, 1.9692e-03, -9.9889e-03, 3.0856e-03, 0.0, 0.0),
    4: (-5.7514, -3.8831e-02, -1.2e-02, -2.899e-02, 2.8473e-02, -1.5751e-02, 1.2217e-03, 0.0),
    5: (0.91138, -1.2361e-01, 2.3761e-02, -3.671e-02, 1.6205e-02, 6.9332e-03, -2.7924e-03, 0.0),
    6: (-1.5011, -1.6271e-01, 2.2239e-02, -3.3206e-02, 3.7367e-02, -1.0025e-02, -2.2734e-04, 0.0),
    7: (-3.4525, -5.8742e-02, -5.453e-02, 1.4242e-02, 2.228e-02, -2.394e-02, 5.9007e-03, 0.0),
    8: (17.476, 4.5126e-04, -3.303e-02, 2.8137e-02, -1.8807e-02, -4.2174e-05, 4.2958e-03, -8.8203e-04),
    9: (0.54796, -2.468e-02, -2.7055e-03, 1.8676e-02, -1.3857e-02, 2.1783e-03, 1.2403e-03, 0.0),
    10: (-3.9688, 1.9514e-02, 6.4763e-03, 2.6813e-02, -3.8521e-02, 1.9476e-02, -3.9469e-03, 1.7209e-04),
    11: (-3.383, 1.9971e-02, 6.1736e-02, -4.0343e-02, 1.6839e-02, -4.2732e-03, 4.3026e-04, 1.2278e-06),
    12: (-1.4825, -2.2097e-01, 1.255e-01, -6.1807e-02, 2.143e-02, -4.3671e-03, 4.6971e-04, -2.0727e-05),
    13: (-3.7596, -7.6881e-02, 3.6423e-02, -1.4689e-02, 3.9365e-03, -6.5027e-04, 5.9454e-05, -2.2797e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10073249B2/embodiment-11")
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
