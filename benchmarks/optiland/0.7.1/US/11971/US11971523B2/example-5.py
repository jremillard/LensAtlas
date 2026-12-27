"""US11971523B2/example-5: miniature camera lens, 8 elements, 4.35 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.35 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.3064, None),  # 1: stop
    (2.2063, 0.465, (1.54, 55.9)),
    (6.755, 0.2857, None),
    (11.8218, 0.2, (1.7, 30.3)),
    (2.422, 0.066, None),  # 5
    (3.1283, 0.6733, (1.62, 60.3)),
    (-2.7236, 0.1, None),
    (54.2945, 0.2, (1.61, 61.2)),
    (5.5513, 0.3389, None),
    (100.0, 0.188, (1.7, 30.3)),  # 10
    (-36.903, 0.15, None),
    (11.0119, 0.4237, (1.75, 44.9)),
    (9.4392, 0.6027, None),
    (11.9436, 0.468, (1.54, 55.9)),
    (15.1515, 0.1478, None),  # 15
    (-3.7522, 0.8069, (1.72, 29.6)),
    (6.2003, 0.1439, None),
    (INF, 0.2, (1.52, 64.2)),
    (INF, 0.1, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.0606, -3.23e-03, 7.69e-03, -3.004e-02, 4.8017e-02, -3.472e-02, -9.2e-04, 1.9005e-02, -1.145e-02, 2.176e-03),
    3: (5.8775, 2.598e-03, -5.379e-02, 2.0824e-01, -5.7022e-01, 9.6167e-01, -1.003e+00, 6.3075e-01, -2.1861e-01, 3.1781e-02),
    4: (70.831, -1.2796e-01, 5.2307e-02, -1.0483e-01, 1.5917e-01, -1.3795e-01, 5.5052e-02, 2.396e-03, -9.94e-03, 2.368e-03),
    5: (-0.1305, -1.2018e-01, 8.7654e-02, -1.3956e-01, 1.0754e-01, -1.04e-03, -6.903e-02, 5.9003e-02, -2.215e-02, 3.299e-03),
    6: (0.7344, -2.01e-02, 4.013e-02, -7.718e-02, 4.4723e-02, 1.235e-03, -1.118e-02, 3.338e-03, 8.57e-04, -4.8e-04),
    7: (-0.1136, 2.1327e-02, -9.1e-03, -2.016e-02, 4.9592e-02, -6.399e-02, 5.6768e-02, -3.184e-02, 1.0591e-02, -1.64e-03),
    8: (-80.0, 3.3113e-02, 5.6293e-02, -1.7088e-01, 2.4903e-01, -2.8336e-01, 2.4463e-01, -1.3213e-01, 3.869e-02, -4.72e-03),
    9: (-9.8623, -3.37e-02, 1.0139e-01, -1.8528e-01, 2.7378e-01, -3.6372e-01, 3.4434e-01, -2.015e-01, 6.6051e-02, -9.45e-03),
    10: (-80.0, -6.526e-02, -5.952e-02, 1.3234e-01, -1.5431e-01, 1.6922e-01, -1.7991e-01, 1.1965e-01, -3.925e-02, 4.739e-03),
    11: (72.1205, 2.6984e-02, -1.9846e-01, 2.9751e-01, -3.0564e-01, 2.8418e-01, -2.3501e-01, 1.3525e-01, -4.317e-02, 5.706e-03),
    12: (26.69, 4.6022e-02, -1.3454e-01, 1.0837e-01, -3.079e-02, -4.796e-02, 6.9427e-02, -4.308e-02, 1.3681e-02, -1.79e-03),
    13: (32.891, -1.95e-02, -3.226e-02, 2.2033e-02, -1.365e-02, 2.451e-03, 3.214e-03, -2.85e-03, 9.37e-04, -1.1e-04),
    14: (37.9529, -1.0297e-01, -3.778e-02, -4.215e-02, 1.2237e-01, -1.3531e-01, 8.6357e-02, -3.23e-02, 6.4e-03, -5e-04),
    15: (-6.8098, -1.152e-02, -7.14e-02, 5.3947e-02, -1.248e-02, -6.38e-03, 5.427e-03, -1.65e-03, 2.36e-04, -1.3e-05),
    16: (-0.1958, 1.0585e-02, 2.763e-03, 1.0237e-02, -1.359e-02, 6.659e-03, -1.82e-03, 3.14e-04, -3.6e-05, 2.25e-06),
    17: (-6.1297, -4.183e-02, 2.3348e-02, -9.36e-03, 2.358e-03, -3.8e-04, 3.72e-05, -2.2e-06, 6.67e-08, -7.3e-10),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14, 8: 16}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11971523B2/example-5")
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
