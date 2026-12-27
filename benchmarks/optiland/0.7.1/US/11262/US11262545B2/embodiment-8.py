"""US11262545B2/embodiment-8: camera lens, 6 elements, 12.15 mm, f/3.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 12.15 / 3.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.596, None),  # 1
    (3.76, 2.1, (1.544, 56)),
    (48.848, 0.048, None),
    (7.956, 0.369, (1.583, 30.2)),
    (2.424, 0.108, None),  # 5
    (4.016, 0.614, (1.544, 56)),
    (-15.21, 0.013, None),
    (INF, 0.082, None),  # 8: stop
    (26.794, 1.322, (1.583, 30.2)),
    (2.581, 0.262, None),  # 10
    (19.485, 0.992, (1.679, 18.4)),
    (-32.755, 0.088, None),
    (3.029, 0.483, (1.614, 26)),
    (3.526, 0.64, None),
    (INF, 0.3, (1.517, 64.2)),  # 15
    (INF, 4.885, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.67045, -2.0116e-03, -2.6437e-04, 1.7736e-06, 6.112e-07, -4.3992e-07, 0.0, 0.0),
    3: (-46.794, 4.8645e-03, -2.8038e-03, 1.4225e-03, -4.2238e-04, 4.5741e-05, 0.0, 0.0),
    4: (16.203, -3.7739e-02, 1.8587e-02, -7.8671e-03, 1.6082e-03, -1.6515e-04, 0.0, 0.0),
    5: (0.68345, -6.308e-02, 2.7788e-02, -1.4023e-02, 2.9802e-03, -3.8785e-04, 0.0, 0.0),
    6: (0.0, 4.5174e-03, -2.5431e-03, -8.5223e-05, -5.281e-05, -3.3864e-05, 0.0, 0.0),
    7: (0.0, 8.418e-04, -2.2821e-03, -2.3898e-04, 1.9337e-04, -2.6851e-05, 0.0, 0.0),
    9: (-1.0, -3.2464e-02, 9.6011e-03, -1.2627e-03, -4.0352e-04, 1.3091e-04, 0.0, 0.0),
    10: (-2.7997, 1.203e-02, -1.7327e-02, 1.8368e-02, -7.0646e-03, 1.0913e-03, 0.0, 0.0),
    11: (90.0, 7.1369e-02, -5.4481e-02, 3.6285e-02, -1.3872e-02, 2.4425e-03, -1.3971e-04, 0.0),
    12: (-1.0, 4.906e-02, -5.7686e-02, 5.9017e-02, -2.7621e-02, 5.5049e-03, -3.3622e-04, 0.0),
    13: (-13.874, -1.2494e-02, -6.7359e-02, 6.852e-02, -3.0146e-02, 5.2959e-03, -1.187e-04, -2.5616e-05),
    14: (-19.692, -3.286e-02, -1.6663e-02, 1.4395e-02, -2.912e-03, -1.7909e-03, 9.4766e-04, -1.2836e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11262545B2/embodiment-8")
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
