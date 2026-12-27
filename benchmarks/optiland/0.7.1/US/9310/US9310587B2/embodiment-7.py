"""US9310587B2/embodiment-7: miniature camera lens, 5 elements, 3.32 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.32 / 2.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.06, None),  # 1: stop
    (-62.5, 0.488, (1.535, 56.3)),
    (-1.299, 0.129, None),
    (6.986, 0.19, (1.639, 23.5)),
    (1.673, 0.285, None),  # 5
    (-17.749, 0.521, (1.544, 55.9)),
    (-4.553, 0.445, None),
    (-0.819, 0.3, (1.544, 55.9)),
    (-0.947, 0.094, None),
    (0.954, 0.56, (1.544, 55.9)),  # 10
    (0.923, 0.8, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.762, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.0, -1.5337e-01, -8.5482e-02, -8.0446e-02, -4.7284e-02, -2.4943e-02, -7.2963e-02, -1.7997e-01),
    3: (-8.9271, -2.1541e-01, -8.4831e-02, 1.4595e-01, -2.0255e-01, -3.0737e-01, 8.6609e-01, -5.784e-01),
    4: (-30.0, 2.0004e-01, -6.4269e-01, 1.0102e+00, -1.2664e+00, 1.1034e+00, -5.1044e-01, 8.3011e-02),
    5: (-9.7711, 8.2815e-02, -1.1085e-01, -4.7754e-03, -1.2335e-02, 1.0903e-01, -9.8784e-02, 2.6846e-02),
    6: (5.0, -1.0337e-01, 1.8312e-01, -2.4493e-01, 3.8288e-01, -4.0292e-01, 2.1077e-01, -4.0865e-02),
    7: (6.9576, -4.8542e-02, 1.1025e-01, -1.6923e-01, 9.7321e-02, -2.0069e-02, -6.436e-03, 4.3233e-03),
    8: (-3.0062, 3.3744e-01, -4.6245e-01, 5.2033e-01, -4.301e-01, 2.2436e-01, -6.6665e-02, 8.6938e-03),
    9: (-1.4154, 2.2405e-01, -1.8438e-01, 1.4812e-01, -6.9064e-02, 1.86e-02, -2.3544e-03, 8.3553e-05),
    10: (-2.7163, -1.028e-01, 2.8994e-02, -2.0735e-02, 1.2194e-02, -4.2675e-03, 7.9242e-04, -5.8693e-05),
    11: (-2.821, -6.2627e-02, 2.7808e-03, 3.8755e-03, -1.5893e-03, 2.6678e-04, -2.0661e-05, 5.6292e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9310587B2/embodiment-7")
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
