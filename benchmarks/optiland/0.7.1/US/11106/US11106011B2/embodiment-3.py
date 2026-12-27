"""US11106011B2/embodiment-3: miniature camera lens, 7 elements, 5.99 mm, f/1.78. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 5.99 / 1.78

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.995, 1.155, (1.545, 56)),  # 1
    (-67.38, 0.12, None),
    (-4.157, 0.23, (1.66, 20.4)),
    (108.627, 0.439, None),
    (INF, -0.319, None),  # 5: stop
    (2.717, 0.369, (1.535, 56.3)),
    (3.507, 0.456, None),
    (-24.308, 0.303, (1.669, 19.4)),
    (-17.296, 0.5, None),
    (16.547, 0.24, (1.65, 21.5)),  # 10
    (18.969, 0.425, None),
    (-5.944, 0.257, (1.559, 40.4)),
    (2.661, 0.078, None),
    (2.278, 0.383, (1.66, 20.4)),
    (5.175, 0.3, None),  # 15
    (INF, 0.21, (1.517, 64.2)),
    (INF, 1.116, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-1.238, 1.2991e-02, 6.8654e-04, 4.9266e-04, -2.5856e-04, -1.1765e-05, 0.0, 0.0),
    2: (-90.0, 7.6529e-02, -5.622e-02, 1.9809e-02, -3.5038e-03, 2.3385e-04, 0.0, 0.0),
    3: (-36.044, 2.4389e-01, -2.0423e-01, 9.5558e-02, -2.2321e-02, 2.0651e-03, 0.0, 0.0),
    4: (-60.26, 2.5674e-01, -9.0587e-02, -7.5192e-02, 8.6517e-02, -2.133e-02, 0.0, 0.0),
    6: (-51.729, 1.6779e-01, -4.4542e-02, -8.3189e-02, 7.5965e-02, -1.4848e-02, -1.1883e-03, 0.0),
    7: (-46.414, 6.0349e-02, 4.5544e-05, -5.7471e-02, 4.0871e-02, -9.0353e-03, 0.0, 0.0),
    8: (78.51, 7.286e-03, -5.1496e-03, -4.7994e-03, -1.9556e-03, 8.1393e-04, 0.0, 0.0),
    9: (90.0, -9.8107e-03, -5.2464e-03, -6.0639e-03, -1.0312e-03, 7.7258e-05, 0.0, 0.0),
    10: (-72.955, -1.9062e-01, 1.6575e-01, -3.921e-01, 4.4297e-01, -2.2809e-01, 6.9248e-03, 1.9877e-02),
    11: (88.778, -1.8949e-01, 1.7148e-01, -3.6239e-01, 4.8765e-01, -3.472e-01, 1.1828e-01, -1.4596e-02),
    12: (15.434, -1.5439e-01, 8.0536e-02, -1.2133e-01, 1.7121e-01, -1.0613e-01, 2.2407e-02, 3.9705e-06),
    13: (-90.0, -1.0664e-01, 5.466e-03, 4.4982e-02, -3.4097e-02, 9.4675e-03, -9.3212e-04, 0.0),
    14: (-35.176, -1.2809e-01, 7.3526e-02, -2.6095e-02, 6.4102e-03, -8.1754e-04, 1.6551e-05, 0.0),
    15: (4.5922, -1.6594e-01, 1.0508e-01, -5.8833e-02, 2.409e-02, -5.9823e-03, 7.997e-04, -4.4931e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11106011B2/embodiment-3")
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
