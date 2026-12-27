"""US9151931B1/embodiment-5: miniature camera lens, 5 elements, 4.21 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.21 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.282, None),  # 1: stop
    (1.593, 0.483, (1.535, 55.7)),
    (-21.698, 0.082, None),
    (5.57, 0.24, (1.639, 23.5)),
    (1.814, 0.617, None),  # 5
    (-16.31, 0.698, (1.544, 55.9)),
    (-30.335, 0.231, None),
    (2.062, 0.35, (1.544, 55.9)),
    (98.901, 0.714, None),
    (-3.081, 0.616, (1.535, 55.7)),  # 10
    (3.434, 0.3, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.275, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.36554, 2.7377e-04, 1.204e-02, 6.5093e-03, 8.5822e-03, -1.5481e-03, 2.4296e-02, -7.8472e-03),
    3: (-43.344, 3.3991e-02, 2.7196e-02, -4.9366e-03, -1.0136e-04, -2.3831e-02, 2.1903e-02, -2.1618e-02),
    4: (-85.036, -6.2642e-03, 4.8463e-02, -4.9252e-02, -8.4393e-02, 1.5421e-03, 1.5125e-01, -1.7039e-01),
    5: (-1.3498, -3.2173e-02, 1.2106e-01, -4.9658e-02, -5.285e-02, 4.8363e-02, -2.6032e-02, 2.8404e-02),
    6: (77.507, -8.0734e-02, 1.0277e-01, -2.0825e-01, 2.5731e-01, -1.9442e-01, 8.1829e-02, -1.3904e-02),
    7: (45.828, -2.8169e-01, 1.4147e-01, -3.8102e-02, -7.0472e-02, 9.1222e-02, -4.5963e-02, 8.6262e-03),
    8: (-7.2012, -8.3361e-02, -2.4127e-03, -1.4841e-02, 7.0442e-04, 3.8155e-05, -1.9074e-04, 2.8884e-04),
    9: (74.318, 2.9238e-02, -6.4703e-02, 2.9858e-02, -1.3055e-02, 3.1095e-03, -1.0245e-04, -3.9332e-05),
    10: (1.0691, -1.876e-01, 9.7169e-02, -5.2989e-02, 4.7901e-02, -2.6773e-02, 6.8168e-03, -6.5986e-04),
    11: (1.0587, -1.6017e-01, 7.1968e-02, -3.2294e-02, 1.0365e-02, -2.1376e-03, 2.4293e-04, -1.1617e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9151931B1/embodiment-5")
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
