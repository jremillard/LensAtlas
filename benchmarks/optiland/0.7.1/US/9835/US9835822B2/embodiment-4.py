"""US9835822B2/embodiment-4: miniature camera lens, 8 elements, 5.98 mm, f/1.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.98 / 1.75

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.631, None),  # 1: stop
    (2.663, 0.847, (1.544, 55.9)),
    (7.722, 0.07, None),
    (8.19, 0.32, (1.544, 55.9)),
    (-203.717, 0.04, None),  # 5
    (3.272, 0.305, (1.639, 23.5)),
    (1.841, 0.386, None),
    (6.833, 0.856, (1.544, 55.9)),
    (14.941, 0.071, None),
    (18.422, 0.557, (1.544, 55.9)),  # 10
    (-17.286, 0.347, None),
    (-2.939, 0.408, (1.639, 23.5)),
    (-3.98, 0.038, None),
    (3.405, 0.666, (1.544, 55.9)),
    (4.339, 0.441, None),  # 15
    (3.413, 0.82, (1.544, 55.9)),
    (2.139, 0.55, None),
    (INF, 0.444, (1.517, 64.2)),
    (INF, 0.328, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.16741, -1.9329e-03, -1.3476e-03, 3.2383e-03, -2.0079e-03, 6.0645e-04, -7.1566e-05, 0.0),
    3: (-48.781, -4.098e-02, 5.0523e-02, -3.1314e-02, 1.1208e-02, -2.1005e-03, 1.4723e-04, 0.0),
    4: (-85.057, -1.0379e-03, 1.4686e-04, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (90.0, 3.4487e-03, 4.8289e-05, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (-32.961, -5.3092e-02, 5.8196e-02, -3.3237e-02, 1.1053e-02, -2.118e-03, 1.5942e-04, 0.0),
    7: (-12.325, 3.6654e-02, -3.23e-02, 3.1945e-02, -1.6716e-02, 4.3287e-03, -4.2417e-04, 0.0),
    8: (-34.895, -1.3773e-03, -9.3182e-05, 1.9786e-03, -1.4877e-03, 3.8512e-04, -1.4021e-05, 0.0),
    9: (57.255, -2.0577e-04, -2.6911e-03, -6.9743e-04, -2.1388e-04, 5.0674e-06, 0.0, 0.0),
    10: (90.0, -4.7486e-03, -3.0559e-03, -7.5567e-04, 3.8795e-05, 1.3071e-05, 0.0, 0.0),
    11: (-20.818, -3.5896e-02, 1.737e-02, -6.8386e-03, -3.3883e-03, 4.1256e-03, -1.2572e-03, 1.2611e-04),
    12: (0.68347, -1.2917e-02, 3.593e-02, -2.7037e-02, 1.1765e-02, -2.3058e-03, 1.4753e-04, 0.0),
    13: (-4.7778, -5.1986e-02, 3.7822e-02, -1.9337e-02, 6.3981e-03, -1.0824e-03, 7.0003e-05, 0.0),
    14: (-13.541, -1.2789e-02, 5.0232e-03, -5.3472e-03, 1.4749e-03, -2.4552e-04, 1.8979e-05, 0.0),
    15: (-20.305, -3.2998e-03, 1.4032e-03, -1.6951e-03, 3.3299e-04, -2.305e-05, 4.7206e-07, 0.0),
    16: (-1.0756, -1.1664e-01, 2.6825e-02, -3.7535e-03, 3.9729e-04, -3.0447e-05, 1.4118e-06, -2.9095e-08),
    17: (-1.4857, -8.6893e-02, 2.3481e-02, -4.8359e-03, 6.676e-04, -5.5999e-05, 2.5393e-06, -4.7365e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14, 8: 16}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9835822B2/embodiment-4")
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
