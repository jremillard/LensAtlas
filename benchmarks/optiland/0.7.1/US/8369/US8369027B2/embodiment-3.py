"""US8369027B2/embodiment-3: miniature camera lens, 5 elements, 3.29 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.29 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.75126, 0.407, (1.544, 55.9)),  # 1
    (-6.6603, -0.033, None),
    (INF, 0.133, None),  # 3: stop
    (-5.5198, 0.28, (1.634, 23.8)),
    (-31.25, 0.503, None),  # 5
    (-2.1027, 0.252, (1.607, 26.6)),
    (13.1068, 0.13, None),
    (-6.9367, 0.718, (1.544, 55.9)),
    (-0.5623, 0.08, None),
    (8.3333, 0.291, (1.544, 55.9)),  # 10
    (0.66197, 0.55, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.825, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-11.9058, 1.76296e-01, -4.97147e-01, 3.36502e-01, -4.50765e-01, -8.94101e-01, 1.04242e+00, -2.15777e-02),
    2: (-49.0, -4.006e-01, 7.10267e-01, -1.65334e+00, 1.98721e+00, -1.97396e+00, 1.49388e+00, 1.02215e-06),
    4: (-36.339, -3.38598e-01, 1.60107e+00, -3.33248e+00, 3.81276e+00, 1.41467e+00, -4.51671e+00, 9.95514e-07),
    5: (-38.5069, -9.07143e-02, 4.06456e-01, 4.99846e-01, -2.50655e+00, 3.44439e+00, -1.14527e+00, 9.95953e-07),
    6: (3.70336, -4.77148e-01, -2.02311e-01, 1.04828e+00, 1.20936e+00, -1.91051e+00, -6.67573e-03, 0.0),
    7: (-29.2927, -6.43523e-01, 6.9436e-01, -6.88203e-01, 8.83642e-01, -4.49658e-01, 1.95708e-02, 0.0),
    8: (-9.78407, -5.09732e-01, 9.92757e-01, -1.18008e+00, 1.11558e+00, -7.03563e-01, 2.29774e-01, -2.97738e-02),
    9: (-3.36436, -3.89047e-01, 5.04368e-01, -4.2821e-01, 4.09006e-01, -2.23287e-01, 3.42697e-02, 5.01789e-03),
    10: (0.0, -4.94928e-02, -1.94479e-03, 3.24772e-02, -4.32102e-02, 2.96461e-02, -1.00899e-02, 1.30658e-03),
    11: (-6.16085, -1.45204e-01, 1.09582e-01, -6.77638e-02, 2.60765e-02, -5.44936e-03, 4.50929e-04, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8369027B2/embodiment-3")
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
