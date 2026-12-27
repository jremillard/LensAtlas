"""US8908288B2/embodiment-11: miniature camera lens, 5 elements, 3.38 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.38 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.044, None),  # 1: stop
    (2.829, 0.526, (1.542, 62.9)),
    (18.115, 0.17, None),
    (8.059, 0.518, (1.544, 55.9)),
    (-4.486, 0.183, None),  # 5
    (-2.732, 0.3, (1.633, 23.4)),
    (43.06, 0.236, None),
    (-8.964, 1.008, (1.544, 55.9)),
    (-0.782, 0.071, None),
    (4.343, 0.483, (1.53, 55.8)),  # 10
    (0.678, 0.8, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.415, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-3.5898, -2.8347e-02, -5.1628e-03, -1.0862e-01, 7.8393e-02, -8.7563e-02, 0.0),
    3: (-10.581, -1.4419e-01, -1.5033e-01, 6.6869e-02, -1.1747e-01, 3.3716e-02, 0.0),
    4: (-2.8083, -1.3584e-01, -1.5135e-01, -7.7117e-02, -8.4388e-02, 6.1352e-03, 0.0),
    5: (-13.692, -4.8495e-02, -1.6861e-01, -1.1191e-03, 1.836e-02, -8.4816e-03, 0.0),
    6: (-5.8195, -1.0091e-01, -4.3362e-02, -9.627e-03, 6.1859e-02, -2.0663e-02, 0.0),
    7: (15.0, -6.9301e-02, 1.8098e-03, 7.4869e-03, 3.9952e-03, -2.242e-03, 0.0),
    8: (-9.2801, -1.4512e-02, -3.3456e-02, -4.2048e-02, 2.432e-02, 4.3883e-04, 0.0),
    9: (-3.679, -8.9191e-02, 1.9854e-03, -9.9394e-04, -2.2996e-03, -9.2784e-05, 1.0438e-03),
    10: (-11.792, -8.9723e-02, -5.0317e-02, 3.4577e-02, -2.806e-03, -1.9269e-03, 2.6607e-04),
    11: (-4.2076, -7.6135e-02, 1.9191e-02, -3.2994e-03, 4.0525e-04, -5.124e-05, 3.4562e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8908288B2/embodiment-11")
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
