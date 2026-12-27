"""US9244256B2/embodiment-9: miniature camera lens, 5 elements, 3.64 mm, f/2.23. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.64 / 2.23

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.043, None),  # 1: stop
    (4.517, 0.398, (1.542, 62.9)),
    (INF, 0.05, None),
    (1.906, 0.28, (1.65, 21.4)),
    (1.777, 0.313, None),  # 5
    (INF, 0.529, (1.544, 55.9)),
    (-2.335, 0.517, None),
    (-0.54, 0.397, (1.65, 21.4)),
    (-1.04, 0.03, None),
    (INF, 0.022, None),  # 10
    (1.537, 1.092, (1.535, 55.7)),
    (-100.0, 1.0, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.856, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (3.8049, -1.8755e-02, 3.4819e-02, -3.9486e-01, 9.5118e-01, -1.3777e+00, 1.0455e+00, -3.4628e-01),
    3: (-1.0, -8.9505e-02, 6.5767e-02, -2.5002e-01, 2.1751e-01, -1.7127e-01, 1.5965e-01, -7.2472e-02),
    4: (-24.888, 2.5547e-01, -8.5093e-01, 2.0224e+00, -3.6307e+00, 3.9348e+00, -2.3149e+00, 5.5838e-01),
    5: (-3.6448, -8.6338e-02, 6.0525e-02, -4.9e-02, -1.971e-01, 3.3178e-01, -2.5756e-01, 8.3268e-02),
    6: (-1.0, -1.4898e-01, 1.2475e-01, -5.8628e-01, 1.1931e+00, -1.4055e+00, 9.0323e-01, -2.2306e-01),
    7: (-3.7022, -1.7671e-01, 1.2162e-01, -2.8731e-01, 3.3174e-01, -1.0808e-01, -4.643e-02, 3.0851e-02),
    8: (-1.4479, 1.4944e-01, -6.2256e-01, 1.2257e+00, -1.2185e+00, 7.5354e-01, -3.0304e-01, 5.6955e-02),
    9: (-1.0527, 1.3273e-01, -2.5646e-01, 3.414e-01, -2.0799e-01, 6.1578e-02, -7.0544e-03, -2.8211e-05),
    11: (-1.3936, -1.4954e-01, 8.9353e-02, -4.2885e-02, 1.3198e-02, -2.3578e-03, 2.2171e-04, -8.4599e-06),
    12: (-90.0, 6.7126e-02, -5.9172e-02, 2.6795e-02, -8.1405e-03, 1.5662e-03, -1.6697e-04, 7.3796e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9244256B2/embodiment-9")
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
