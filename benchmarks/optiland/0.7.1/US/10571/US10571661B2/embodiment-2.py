"""US10571661B2/embodiment-2: miniature camera lens, 8 elements, 3.86 mm, f/1.47. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.86 / 1.47

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.358, None),  # 1: stop
    (1.873, 0.521, (1.545, 56)),
    (3.234, 0.082, None),
    (2.316, 0.202, (1.671, 19.5)),
    (1.758, 0.16, None),  # 5
    (2.045, 0.503, (1.544, 56)),
    (6.865, 0.048, None),
    (INF, 0.339, None),
    (-32.701, 0.26, (1.671, 19.5)),
    (9.863, 0.085, None),  # 10
    (-4.301, 0.484, (1.544, 56)),
    (-1.76, 0.075, None),
    (112.292, 0.364, (1.671, 19.5)),
    (-22.222, 0.423, None),
    (1.902, 0.34, (1.544, 56)),  # 15
    (1.113, 0.359, None),
    (-6.996, 0.35, (1.544, 56)),
    (-93.135, 0.25, None),
    (INF, 0.1, (1.517, 64.2)),
    (INF, 0.108, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.13524, -1.3031e-04, 1.5256e-03, -2.9479e-02, 3.1224e-02, -2.1644e-02, 4.6368e-03, 0.0, 0.0, 0.0),
    3: (0.53969, -4.2969e-02, -7.5619e-02, 7.5476e-02, -3.4856e-02, 5.3303e-03, 0.0, 0.0, 0.0, 0.0),
    4: (-19.953, 2.0893e-02, -1.8379e-01, 3.0327e-01, -2.1831e-01, 8.8695e-02, -1.598e-02, 0.0, 0.0, 0.0),
    5: (-9.9928, -1.7829e-03, -7.7109e-02, 1.8403e-01, -1.2731e-01, 3.6808e-02, -1.0098e-04, 0.0, 0.0, 0.0),
    6: (-9.4801, 4.9091e-02, -1.0889e-01, 1.1772e-01, -8.7029e-02, 2.0446e-02, 5.4879e-03, -6.3288e-14, 0.0, 0.0),
    7: (9.317, -2.7703e-02, -2.4663e-02, -7.6394e-03, -1.2633e-02, 9.7559e-03, -9.8383e-04, 0.0, 0.0, 0.0),
    9: (90.0, -2.0881e-01, 9.025e-02, -2.329e-01, 3.0447e-01, -1.4061e-01, -6.9724e-03, 1.5001e-02, 0.0, 0.0),
    10: (51.627, -3.3392e-01, 9.3714e-01, -2.0276e+00, 2.2804e+00, -1.3713e+00, 4.1305e-01, -4.8314e-02, 9.8183e-06, 0.0),
    11: (9.3342, -2.0264e-01, 1.3512e+00, -2.9796e+00, 3.4675e+00, -2.3369e+00, 9.1943e-01, -2.0171e-01, 2.0189e-02, 0.0),
    12: (-0.96236, 1.581e-01, -3.6216e-01, 4.6587e-01, -3.3558e-01, 1.3221e-01, -2.4771e-02, 1.4573e-03, 0.0, 0.0),
    13: (6.0, 2.3064e-01, -6.1552e-01, 7.3141e-01, -5.9386e-01, 3.2191e-01, -1.1329e-01, 2.3359e-02, -2.094e-03, 0.0),
    14: (-90.0, 9.598e-02, -2.004e-01, 1.481e-01, -7.038e-02, 2.0538e-02, -3.1945e-03, 2.0064e-04, 0.0, 0.0),
    15: (-7.2554, -2.7196e-01, 1.5314e-01, -7.0242e-02, 2.163e-02, -1.5091e-03, -1.2865e-03, 4.3817e-04, -5.6988e-05, 2.7666e-06),
    16: (-3.7601, -2.1167e-01, 1.5311e-01, -8.9515e-02, 3.6277e-02, -9.46e-03, 1.5354e-03, -1.4866e-04, 7.7983e-06, -1.6911e-07),
    17: (-67.96, -5.3883e-02, 7.3396e-02, -5.9767e-02, 2.8548e-02, -8.3072e-03, 1.4891e-03, -1.6026e-04, 9.494e-06, -2.38e-07),
    18: (90.0, -5.4065e-02, 6.1904e-02, -3.4069e-02, 1.1055e-02, -2.3126e-03, 3.1694e-04, -2.75e-05, 1.3682e-06, -2.967e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 9, 5: 11, 6: 13, 7: 15, 8: 17}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10571661B2/embodiment-2")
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
