"""USRE46747E/embodiment-10: miniature camera lens, 5 elements, 2.18 mm, f/2.37. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.18 / 2.37

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.106, None),  # 1: stop
    (0.94622, 0.311, (1.544, 55.9)),
    (2.62146, 0.059, None),
    (2.20241, 0.23, (1.65, 21.4)),
    (1.44983, 0.152, None),  # 5
    (107.6054, 0.309, (1.544, 55.9)),
    (-1.41396, 0.184, None),
    (-0.77059, 0.245, (1.65, 21.4)),
    (-0.88432, 0.156, None),
    (1.34089, 0.443, (1.544, 55.9)),  # 10
    (0.67884, 0.3, None),
    (INF, 0.1, (1.516, 64.1)),
    (INF, 0.235, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0146061, 3.37599e-02, 7.78434e-02, 7.69186e-01, -9.98338e-01, -1.10184e+00, 8.55183e-02, 0.0),
    3: (-70.0, -3.03077e-01, 3.05948e-01, -1.97098e+00, 6.04596e+00, 2.45861e-02, -1.22676e-01, 0.0),
    4: (-39.6271, -7.77909e-01, -1.95684e-02, -2.03011e-01, 4.23651e+00, -3.52173e-02, 7.84952e-02, 0.0),
    5: (-10.2906, -2.14063e-01, 2.35089e-01, -1.5808e+00, 2.91597e+00, -3.96619e-02, 2.46422e-02, -1.818e+00),
    6: (3.0, -2.28979e-01, 6.69017e-02, 1.286e+00, -3.37515e+00, -1.70242e+00, 2.93705e+00, 0.0),
    7: (0.270188, -1.70333e-01, 2.19899e-01, 7.98596e-01, 2.51173e+00, 8.92554e-01, 2.55808e-03, -4.65095e-01),
    8: (-4.14893, 2.04663e-02, -6.09374e-01, 1.78921e+00, -1.13233e+00, -2.91155e-02, -1.18708e-01, 0.0),
    9: (-1.20712, 5.18742e-01, -4.22724e-01, 1.40891e-01, 2.88751e-01, -8.26757e-02, -1.9688e-01, 0.0),
    10: (-24.8815, -4.22592e-01, 1.6921e-01, -1.70236e-02, 2.1153e-02, 1.00165e-02, -2.06915e-03, -5.67914e-02),
    11: (-6.63032, -2.00639e-01, 9.10051e-02, -3.93732e-02, 3.33614e-03, -9.89022e-04, 6.25253e-04, -6.01017e-03),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("USRE46747E/embodiment-10")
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
