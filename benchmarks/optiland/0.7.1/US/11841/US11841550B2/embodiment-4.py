"""US11841550B2/embodiment-4: miniature camera lens, 6 elements, 3.79 mm, f/2.44. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.79 / 2.44

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.18, None),  # 1: stop
    (-1.584, 0.253, (1.669, 19.5)),
    (-1.847, 0.03, None),
    (-22.127, 0.778, (1.544, 56)),
    (-2.163, 0.035, None),  # 5
    (INF, 3.0, (1.517, 64.2)),
    (INF, 0.064, None),
    (-10.892, 0.22, (1.679, 18.4)),
    (6.199, 0.258, None),
    (74.913, 1.215, (1.544, 56)),  # 10
    (-2.023, 0.035, None),
    (3.973, 0.313, (1.529, 45.4)),
    (1.27, 0.061, None),
    (0.736, 0.46, (1.534, 55.9)),
    (0.885, 0.7, None),  # 15
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.242, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-2.9519, 5.1286e-02, -3.1593e-01, 1.2101e+00, -2.5598e+00, 2.8468e+00, -1.2798e+00, 0.0),
    3: (-3.0012, 1.3745e-03, 1.5514e-01, -7.3936e-01, 1.6908e+00, -1.7894e+00, 7.2171e-01, 0.0),
    4: (-15.219, -6.3653e-02, 2.6133e-02, -2.3064e-01, 5.939e-01, -6.5805e-01, 2.545e-01, 0.0),
    5: (1.6045, -2.4797e-02, 6.6045e-02, -1.3514e-01, 1.5752e-01, -9.2039e-02, 2.0768e-02, 0.0),
    8: (-48.609, -1.4153e-02, 3.1479e-02, -9.9201e-03, 6.5648e-04, 2.2144e-04, -3.3685e-05, 0.0),
    9: (2.8452, -3.2152e-03, -7.7501e-03, 2.0343e-02, -1.0615e-02, 2.3251e-03, -1.9337e-04, 0.0),
    10: (-1.0, 4.9945e-02, -7.0754e-02, 5.0332e-02, -1.7245e-02, 2.9729e-03, -2.0683e-04, 0.0),
    11: (-1.1613, 2.3338e-02, -2.8593e-02, 1.7636e-02, -4.5296e-03, 5.2989e-04, -1.7893e-05, 0.0),
    12: (-7.7949, 1.1192e-01, -1.2254e-01, 6.9018e-02, -2.2146e-02, 3.7546e-03, -2.6874e-04, 0.0),
    13: (-8.8069, 7.1281e-02, -4.756e-02, 1.0366e-02, 9.2117e-04, -8.2449e-04, 9.2741e-05, 0.0),
    14: (-2.771, 4.116e-02, -8.9831e-02, 1.4061e-02, 1.3561e-02, -6.6767e-03, 1.1388e-03, -6.8335e-05),
    15: (-1.9901, 5.0659e-02, -1.566e-01, 9.4882e-02, -2.9465e-02, 5.1171e-03, -4.6861e-04, 1.747e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 8, 4: 10, 5: 12, 6: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11841550B2/embodiment-4")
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
