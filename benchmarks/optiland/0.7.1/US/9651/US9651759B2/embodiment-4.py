"""US9651759B2/embodiment-4: miniature camera lens, 6 elements, 3.21 mm, f/2.35. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.21 / 2.35

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.06, None),  # 1: stop
    (-245.761, 0.2, (1.535, 55.7)),
    (38.629, 0.2, None),
    (1.952, 0.661, (1.535, 55.7)),
    (-3.103, 0.1, None),  # 5
    (36.569, 0.232, (1.64, 23.3)),
    (2.297, 0.548, None),
    (-6.683, 0.494, (1.544, 55.9)),
    (-1.981, 0.152, None),
    (-0.877, 0.235, (1.661, 20.4)),  # 10
    (-1.061, 0.1, None),
    (1.339, 0.831, (1.544, 55.9)),
    (0.929, 0.7, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.126, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-90.0, -1.8844e-01, -8.7305e-02, 6.5247e-02, -3.233e-03, -9.1908e-02, 9.7886e-02, 0.0),
    3: (-90.0, -2.9105e-01, -8.0384e-02, 2.1605e-01, -1.1871e-01, 0.0, 0.0, 0.0),
    4: (-1.3117, -5.7011e-02, -7.6116e-02, 9.5191e-02, -3.5613e-02, 0.0, 0.0, 0.0),
    5: (-71.624, -7.7448e-02, 1.1455e-01, -9.7981e-02, -2.9077e-02, 6.2207e-02, -2.1144e-02, 0.0),
    6: (-90.0, -1.2956e-01, 1.926e-01, 1.239e-02, -1.2677e-01, 5.923e-02, -7.2536e-03, 0.0),
    7: (-26.643, -1.6066e-02, 9.5234e-04, 1.5244e-01, -1.9e-01, 1.0365e-01, -2.4726e-02, 0.0),
    8: (-3.4518, -6.8239e-02, 2.6766e-03, -4.9058e-02, -2.0331e-02, 7.3729e-03, 7.0103e-02, -3.4023e-02),
    9: (0.93187, -8.0651e-02, -1.6651e-02, 1.6941e-02, 2.9677e-02, -5.77e-03, -1.5956e-03, 0.0),
    10: (-4.6853, -1.6795e-01, -2.6194e-02, 1.5064e-01, -4.7476e-02, -1.2787e-02, 2.5068e-03, 8.9057e-04),
    11: (-0.54168, 1.6335e-01, -2.562e-02, 4.056e-03, 8.964e-03, -9.4317e-04, -1.7585e-03, 7.8659e-04),
    12: (-13.906, -8.5698e-02, 4.9418e-02, -4.0377e-02, 2.1111e-02, -5.9175e-03, 8.5586e-04, -5.0907e-05),
    13: (-4.8937, -4.5092e-02, 2.0528e-02, -8.6045e-03, 2.2616e-03, -3.6352e-04, 3.2835e-05, -1.2702e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9651759B2/embodiment-4")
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
