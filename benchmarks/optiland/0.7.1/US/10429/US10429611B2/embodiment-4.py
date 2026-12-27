"""US10429611B2/embodiment-4: miniature camera lens, 7 elements, 4.36 mm, f/1.72. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.36 / 1.72

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.407, None),  # 1: stop
    (1.951, 0.459, (1.545, 56.1)),
    (3.273, 0.102, None),
    (2.643, 0.23, (1.669, 19.5)),
    (1.93, 0.286, None),  # 5
    (INF, -0.181, None),
    (2.87, 0.55, (1.545, 56.1)),
    (-38.336, 0.404, None),
    (18.764, 0.28, (1.669, 19.5)),
    (6.738, 0.27, None),  # 10
    (-4.18, 0.461, (1.584, 28.2)),
    (-4.328, 0.05, None),
    (1.448, 0.33, (1.544, 56)),
    (1.843, 0.579, None),
    (2.215, 0.38, (1.534, 55.9)),  # 15
    (1.242, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.383, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.88477, 5.8078e-03, 3.6661e-02, -9.897e-02, 1.3228e-01, -1.0528e-01, 4.3749e-02, -7.3894e-03, 0.0, 0.0),
    3: (-1.0145, -3.381e-02, 1.2913e-01, -3.6607e-01, 4.9377e-01, -3.8559e-01, 1.7255e-01, -3.328e-02, 0.0, 0.0),
    4: (-0.36066, -1.3007e-01, 2.2578e-01, -5.4576e-01, 7.173e-01, -5.1069e-01, 2.007e-01, -3.4808e-02, 0.0, 0.0),
    5: (-3.6607, -8.7082e-02, 1.4967e-01, -3.5507e-01, 3.6062e-01, -1.1675e-01, -1.2444e-02, 8.3582e-03, 0.0, 0.0),
    7: (0.0, -5.7041e-02, 7.7865e-02, -1.8098e-01, 8.79e-02, 1.0094e-01, -9.5993e-02, 2.1318e-02, 0.0, 0.0),
    8: (-90.0, -4.7728e-02, -1.4156e-02, 4.9291e-02, -9.7091e-02, 1.0673e-01, -5.2248e-02, 9.0482e-03, 0.0, 0.0),
    9: (-89.224, -1.3622e-01, -7.6599e-02, 1.1509e-01, -1.058e-01, 1.346e-01, -9.0774e-02, 2.0301e-02, 0.0, 0.0),
    10: (-65.125, -3.7762e-02, -1.1313e-01, 1.5909e-01, -1.9168e-01, 1.797e-01, -8.6578e-02, 1.5734e-02, 2.8166e-05, -8.0078e-07),
    11: (-90.0, 9.5696e-03, 6.6753e-02, -1.2047e-01, 5.1395e-02, -2.6689e-03, -5.9721e-04, -7.6006e-04, 0.0, 0.0),
    12: (-7.9621, -1.4021e-01, 1.7672e-01, -1.0392e-01, 7.4404e-03, 1.6034e-02, -5.9727e-03, 6.3961e-04, 0.0, 0.0),
    13: (-6.7083, 1.4901e-02, -6.9175e-02, 1.9201e-02, -2.5351e-03, -8.7115e-04, 4.25e-04, -4.322e-05, 0.0, 0.0),
    14: (-1.3062, -4.7956e-03, -7.5501e-02, 4.2611e-02, -1.2972e-02, 2.4198e-03, -2.6716e-04, 1.3193e-05, 0.0, 0.0),
    15: (-11.522, -3.1975e-01, 2.4911e-01, -1.4517e-01, 6.3018e-02, -1.8697e-02, 3.5917e-03, -4.2505e-04, 4.6061e-06, -1.1525e-07),
    16: (-6.29, -1.739e-01, 1.1186e-01, -5.5861e-02, 1.9375e-02, -4.6577e-03, 7.5835e-04, -7.855e-05, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13, 7: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10429611B2/embodiment-4")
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
