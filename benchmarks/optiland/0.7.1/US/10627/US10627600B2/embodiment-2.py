"""US10627600B2/embodiment-2: miniature camera lens, 7 elements, 3.53 mm, f/1.72. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.53 / 1.72

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.407, 0.292, (1.545, 56.1)),  # 1
    (6.069, 0.051, None),
    (INF, 0.112, None),  # 3: stop
    (6.562, 0.58, (1.544, 56)),
    (-2.703, 0.03, None),  # 5
    (3.619, 0.24, (1.669, 19.5)),
    (1.835, 0.428, None),
    (5.489, 0.255, (1.669, 19.5)),
    (4.488, 0.204, None),
    (-2.979, 0.664, (1.544, 56)),  # 10
    (-1.08, 0.03, None),
    (-174.535, 0.33, (1.566, 37.4)),
    (8.827, 0.294, None),
    (1.661, 0.342, (1.529, 45.4)),
    (0.858, 0.8, None),  # 15
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.227, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-10.274, -6.9485e-02, -3.9755e-02, -4.2559e-02, 5.6124e-02, -1.3474e-02, 0.0, 0.0),
    2: (-97.607, -8.7137e-02, -1.5314e-01, 2.0671e-01, -1.0922e-01, 2.5714e-02, 0.0, 0.0),
    4: (23.023, -5.152e-02, -6.249e-02, 1.2318e-01, -5.5054e-02, -5.1019e-03, 0.0, 0.0),
    5: (-32.569, -1.1192e-01, 9.6458e-02, -1.1571e-01, 7.0076e-02, -2.1549e-02, 0.0, 0.0),
    6: (2.1035, -1.2276e-01, 6.7054e-02, -1.0001e-01, 4.2279e-02, -8.4857e-04, 0.0, 0.0),
    7: (-0.040919, -2.2209e-01, 2.4661e-01, -3.0551e-01, 2.0793e-01, -7.5791e-02, 1.0354e-02, 0.0),
    8: (2.6502, -1.7757e-01, 1.0916e-01, -1.6724e-01, 1.7191e-01, -1.0157e-01, 2.2457e-02, 0.0),
    9: (2.1709, -2.1829e-01, 2.1658e-01, -2.7477e-01, 1.9698e-01, -7.6777e-02, 1.2916e-02, 0.0),
    10: (0.45551, -1.7628e-01, 4.3688e-01, -5.4406e-01, 3.617e-01, -1.1142e-01, 9.2902e-03, 1.2701e-03),
    11: (-1.0471, 1.519e-01, -2.1907e-01, 2.253e-01, -1.6584e-01, 8.5051e-02, -2.4297e-02, 2.8679e-03),
    12: (99.0, 3.1978e-01, -4.6185e-01, 3.4419e-01, -1.6022e-01, 4.5425e-02, -7.5115e-03, 5.6553e-04),
    13: (7.9586, 2.0373e-01, -3.3096e-01, 2.2447e-01, -8.7407e-02, 1.9476e-02, -2.2768e-03, 1.077e-04),
    14: (-6.5332, -2.0117e-01, 1.019e-02, 2.7771e-02, -9.971e-03, 1.5739e-03, -1.2438e-04, 4.0272e-06),
    15: (-3.3473, -1.8113e-01, 8.8513e-02, -2.7107e-02, 5.3477e-03, -6.6236e-04, 4.6255e-05, -1.3722e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10627600B2/embodiment-2")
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
