"""US12164179B2/embodiment-2: miniature camera lens, 7 elements, 7.127 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 7.127 / 2.05
HALF_FIELD = 41.08

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.706, None),  # 1: stop
    (2.317, 1.023, (1.4959, 81.65)),
    (11.745, 0.113, None),
    (9.867, 0.31, (1.5835, 30.27)),
    (5.022, 0.515, None),  # 5
    (-13.775, 0.403, (1.5438, 56.03)),
    (-16.635, 0.03, None),
    (11.761, 0.381, (1.67, 19.39)),
    (13.186, 0.805, None),
    (-75.57, 0.485, (1.5661, 37.71)),  # 10
    (139.202, 0.324, None),
    (3.723, 0.959, (1.5438, 56.03)),
    (4.804, 0.971, None),
    (-5.606, 0.667, (1.5438, 56.03)),
    (53.39, 0.335, None),  # 15
    (INF, 0.21, (1.5168, 64.2)),
    (INF, 0.374, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.22132, 2.3218e-03, -1.465e-02, 2.5352e-02, -2.6221e-02, 1.6645e-02, -6.653e-03, 1.622e-03, -2.2e-04, 1.2474e-05),
    3: (0.0, -4.5835e-03, -1.2544e-02, 2.7443e-02, -2.8252e-02, 1.7832e-02, -7.1667e-03, 1.7854e-03, -2.5066e-04, 1.4878e-05),
    4: (0.0, -1.5984e-02, 7.7575e-03, 6.6297e-03, -1.1456e-02, 1.0566e-02, -6.1034e-03, 2.1946e-03, -4.3666e-04, 3.6252e-05),
    5: (0.0, 7.4048e-03, -4.7875e-02, 1.4635e-01, -2.3085e-01, 2.2953e-01, -1.4459e-01, 5.6141e-02, -1.224e-02, 1.1542e-03),
    6: (0.0, -2.5799e-03, -2.0565e-02, 5.2558e-02, -8.5991e-02, 8.3756e-02, -5.1411e-02, 1.9671e-02, -4.2655e-03, 4.0093e-04),
    7: (0.0, -1.1225e-01, 2.818e-01, -4.8618e-01, 5.7612e-01, -4.662e-01, 2.4834e-01, -8.2915e-02, 1.5765e-02, -1.3087e-03),
    8: (0.0, -1.203e-01, 2.2412e-01, -3.8246e-01, 4.6435e-01, -3.8404e-01, 2.0762e-01, -7.0009e-02, 1.3392e-02, -1.1133e-03),
    9: (0.0, -3.5511e-02, 7.0871e-03, -2.7283e-03, 1.6996e-03, -1.0522e-03, 2.8103e-04, 1.7286e-05, -1.7979e-05, 1.9765e-06),
    10: (0.0, 1.8586e-02, -3.0995e-02, 2.3183e-02, -1.1974e-02, 3.8599e-03, -7.6648e-04, 8.7274e-05, -4.7425e-06, 7.0217e-08),
    11: (0.0, 2.4267e-03, -2.5105e-02, 1.9271e-02, -8.1611e-03, 2.0843e-03, -3.2722e-04, 3.0987e-05, -1.6282e-06, 3.653e-08),
    12: (-0.6319, -2.3867e-02, -1.492e-02, 8.0515e-03, -2.078e-03, 3.155e-04, -2.891e-05, 1.5727e-06, -4.6919e-08, 5.9362e-10),
    13: (0.0, 3.0158e-03, -1.8118e-02, 6.7053e-03, -1.4814e-03, 2.106e-04, -1.927e-05, 1.0932e-06, -3.481e-08, 4.7323e-10),
    14: (0.0, 1.9176e-02, -2.0847e-02, 5.5309e-03, -7.3726e-04, 5.9041e-05, -2.9836e-06, 9.3775e-08, -1.6827e-09, 1.322e-11),
    15: (0.0, 1.8676e-02, -1.743e-02, 4.0682e-03, -5.0154e-04, 3.7845e-05, -1.8159e-06, 5.4308e-08, -9.2548e-10, 6.87e-12),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12164179B2/embodiment-2")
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
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


lens = build(ROWS, EPD, HALF_FIELD)
out = {"f": value(lens.paraxial.f2())}
out["ih"] = chief_ray_height(lens)
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
