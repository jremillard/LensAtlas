"""US9958645B2/embodiment-8: miniature camera lens, 6 elements, 4.19 mm, f/2.32. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.19 / 2.32

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.244, None),  # 1: stop
    (1.612, 0.524, (1.545, 56.1)),
    (INF, 0.051, None),
    (79.804, 0.23, (1.607, 26.6)),
    (2.769, 0.261, None),  # 5
    (5.164, 0.616, (1.515, 56.5)),
    (24.323, 0.417, None),
    (-8.53, 0.379, (1.584, 28.2)),
    (-81.981, 0.041, None),
    (1.932, 0.375, (1.545, 56.1)),  # 10
    (2.262, 0.426, None),
    (2.065, 0.55, (1.545, 56.1)),
    (1.453, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.336, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.54166, 6.6474e-03, -6.9476e-03, 5.9965e-02, -2.5778e-01, 3.1811e-01, -1.8442e-01, 0.0),
    3: (0.0, -2.1163e-01, 6.7211e-01, -1.3297e+00, 1.4753e+00, -9.8232e-01, 2.6933e-01, 0.0),
    4: (-90.0, -3.2337e-01, 1.2316e+00, -2.5383e+00, 3.2859e+00, -2.4036e+00, 7.5112e-01, 0.0),
    5: (-2.0811, -1.7944e-01, 6.7263e-01, -1.2739e+00, 1.599e+00, -1.004e+00, 2.4064e-01, 0.0),
    6: (-88.478, -3.1311e-02, -1.0219e-01, 3.1884e-01, -6.509e-01, 7.0114e-01, -2.5512e-01, 0.0),
    7: (-62.566, -5.1873e-02, 1.7767e-02, -5.9466e-02, 5.1862e-02, -1.8674e-02, 2.9666e-03, 6.0481e-03),
    8: (14.891, -1.1734e-02, 6.9346e-02, -1.3034e-01, 1.0097e-01, -5.6627e-02, 1.3841e-02, 0.0),
    9: (-6.9119, -9.8917e-02, 9.1908e-02, -4.2539e-02, 3.1634e-03, 4.0377e-03, -1.1861e-03, 6.3469e-05),
    10: (-1.0381, -6.5151e-02, -3.7426e-02, 1.847e-02, -1.5252e-02, 1.144e-02, -3.7352e-03, 4.2425e-04),
    11: (-15.711, 1.4681e-01, -1.7803e-01, 9.3209e-02, -3.0519e-02, 6.3469e-03, -7.7316e-04, 4.188e-05),
    12: (-1.8053, -2.8038e-01, 1.4719e-01, -5.7495e-02, 1.5561e-02, -2.5357e-03, 2.221e-04, -8.068e-06),
    13: (-1.2067, -2.6333e-01, 1.3841e-01, -5.7254e-02, 1.5001e-02, -2.316e-03, 1.9414e-04, -6.8156e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9958645B2/embodiment-8")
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
