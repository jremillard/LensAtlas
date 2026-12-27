"""US8675289B2/embodiment-10: miniature camera lens, 5 elements, 2.86 mm, f/2.07. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.86 / 2.07

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.17, None),  # 1: stop
    (1.3142, 0.429, (1.535, 56.3)),
    (4.5455, 0.198, None),
    (3.6996, 0.24, (1.65, 21.4)),
    (1.56255, 0.087, None),  # 5
    (5.6209, 0.43, (1.53, 55.8)),
    (-1.49727, 0.348, None),
    (-0.72009, 0.27, (1.614, 25.6)),
    (-0.73727, 0.124, None),
    (-28.9855, 0.92, (1.53, 55.8)),  # 10
    (1.51322, 0.35, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.18, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.0155534, -1.42218e-02, 1.45062e-01, -5.03269e-01, 1.06018e+00, -1.10184e+00, 8.55185e-02, 0.0),
    3: (8.84563, -1.38917e-01, 5.53575e-02, 5.4291e-02, -5.70777e-01, 2.45858e-02, -1.22676e-01, 0.0),
    4: (-59.6062, -5.17153e-01, 6.91914e-01, -1.3946e+00, 6.83355e-01, -4.66057e-02, 7.84949e-02, 0.0),
    5: (-12.0071, -2.96791e-01, 4.31789e-01, -5.17382e-01, 6.74296e-02, -3.7384e-02, 1.52831e-02, 0.0),
    6: (-17.6668, -2.31245e-01, 8.54414e-03, 6.25366e-01, -1.46789e-01, -1.70491e+00, 2.94968e+00, -1.818e+00),
    7: (1.20218, -2.61919e-02, -5.97714e-02, 1.78594e-01, 8.11168e-01, -5.25303e-01, -2.83432e-05, 0.0),
    8: (-0.939451, 1.23337e-02, -1.94308e-01, 1.33642e+00, -1.34779e+00, 1.89653e-01, 4.02431e-01, -4.23905e-01),
    9: (-0.666223, 1.27413e-01, 4.03586e-02, 2.07054e-01, 8.09121e-02, -1.56096e-01, -1.03956e-01, 1.08742e-01),
    10: (1.0, -2.39529e-01, 1.0374e-01, -4.96521e-02, 1.21381e-02, 5.31833e-03, -4.75049e-04, -6.22991e-04),
    11: (-7.76717, -9.54901e-02, 4.41261e-02, -2.07573e-02, 5.93182e-03, -9.41511e-04, 6.12254e-05, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8675289B2/embodiment-10")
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
