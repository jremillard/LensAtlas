"""US9823445B2/embodiment-1: miniature camera lens, 7 elements, 1.05 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 1.05 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (13.03, 1.05, (1.589, 61.3)),  # 1
    (2.93, 1.734, None),
    (19.129, 0.7, (1.535, 55.8)),
    (1.301, 1.169, None),
    (-2.421, 0.65, (1.535, 55.8)),  # 5
    (16.459, 0.095, None),
    (2.189, 1.191, (1.583, 30.2)),
    (-2.404, -0.029, None),
    (INF, 0.15, None),  # 9: stop
    (2.672, 0.831, (1.639, 23.5)),  # 10
    (0.56, 0.01, (1.514, 38.8)),
    (0.523, 2.16, (1.535, 55.8)),
    (-2.045, 0.8, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.2, None),  # 15
    (INF, 0.4, (1.517, 64.2)),
    (INF, 0.396, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-83.083, -2.271e-04, 8.8119e-04, 0.0, 0.0, 0.0),
    4: (-0.0975, -4.5986e-02, -1.6728e-02, 0.0, 0.0, 0.0),
    5: (-7.9548, -1.8914e-01, 5.2716e-02, 0.0, 0.0, 0.0),
    6: (-25.526, -1.3362e-01, 4.651e-02, 0.0, 0.0, 0.0),
    7: (-0.87862, -3.6003e-02, 1.0795e-02, 0.0, 0.0, 0.0),
    8: (-9.3984, -7.0989e-03, -3.9076e-03, 0.0, 0.0, 0.0),
    10: (-0.47899, -2.3832e-02, -5.4666e-03, 0.0, 0.0, 0.0),
    11: (-0.8659, -5.6676e-01, 8.2305e-01, -9.7455e-01, 6.0386e-01, -1.5448e-01),
    12: (-1.1602, -1.023e+00, 3.1383e+00, -4.3462e+00, 2.8781e+00, -7.3838e-01),
    13: (-11.732, -1.1066e-01, 1.144e-01, -7.2163e-02, 2.4733e-02, -3.7985e-03),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 10, 7: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9823445B2/embodiment-1")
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
