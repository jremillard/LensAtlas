"""US9588318B2/embodiment-7: miniature camera lens, 6 elements, 5 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5 / 2.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.311, None),  # 1: stop
    (1.75, 0.621, (1.587, 59.6)),
    (11.044, 0.03, None),
    (6.079, 0.25, (1.839, 23.9)),
    (3.054, 0.368, None),  # 5
    (-15.179, 0.626, (1.639, 23.5)),
    (-17.173, 0.359, None),
    (5.721, 0.3, (1.639, 23.5)),
    (4.528, 0.301, None),
    (3.274, 0.42, (1.544, 55.9)),  # 10
    (5.305, 0.652, None),
    (2.454, 0.531, (1.535, 55.7)),
    (1.484, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.44, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.3994, -1.2724e-02, 3.9968e-02, -1.7666e-01, 3.8334e-01, -4.7327e-01, 3.067e-01, -8.376e-02),
    3: (-1.0, -1.1504e-01, 3.4539e-01, -4.2685e-01, 5.0761e-02, 4.8979e-01, -5.7539e-01, 2.0558e-01),
    4: (-4.2791, -1.1533e-01, 3.447e-01, -3.9918e-01, 1.8439e-02, 5.4695e-01, -6.3186e-01, 2.2904e-01),
    5: (-17.097, 3.9095e-02, 1.3803e-02, 1.5874e-01, -5.9467e-01, 9.8709e-01, -7.8651e-01, 2.4926e-01),
    6: (-6.7461, -5.786e-02, 1.5526e-02, -4.6885e-02, 7.011e-02, -7.3563e-02, 6.2634e-02, -1.63e-02),
    7: (5.0, -5.7356e-02, 1.3568e-02, -2.1107e-02, 1.5923e-02, 1.1049e-03, -6.317e-03, 3.6581e-03),
    8: (-10.0, -7.8166e-02, 2.6402e-02, -3.8313e-02, 2.6813e-02, -1.3576e-02, 3.0677e-03, -2.468e-04),
    9: (-7.8368, -5.9078e-02, -4.8141e-03, 1.6513e-02, -1.0143e-02, 3.0472e-03, -4.0138e-04, 1.3082e-05),
    10: (-9.601, 3.9021e-02, -7.0588e-02, 3.2168e-02, -9.4543e-03, 1.9013e-03, -2.1747e-04, 1.0215e-05),
    11: (-80.928, 7.37e-02, -6.811e-02, 2.5533e-02, -5.7394e-03, 7.7092e-04, -5.6229e-05, 1.7051e-06),
    12: (-1.6396, -1.8733e-01, 6.3594e-02, -1.2236e-02, 1.5037e-03, -1.1614e-04, 5.1448e-06, -1.0014e-07),
    13: (-4.7597, -8.8876e-02, 2.6878e-02, -6.0829e-03, 9.1147e-04, -8.0814e-05, 3.883e-06, -7.8812e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9588318B2/embodiment-7")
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
