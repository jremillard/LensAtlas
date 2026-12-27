"""US9880373B2/embodiment-3: miniature camera lens, 5 elements, 6.29 mm, f/2.82. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.29 / 2.82

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.52, None),  # 1: stop
    (1.424, 0.788, (1.515, 56.5)),
    (17.073, 0.353, None),
    (-5.828, 0.332, (1.66, 20.4)),
    (12.961, 0.154, None),  # 5
    (91.911, 0.32, (1.66, 20.4)),
    (15.898, 1.383, None),
    (-3.569, 0.32, (1.544, 56)),
    (6.564, 0.256, None),
    (9.179, 0.864, (1.66, 20.4)),  # 10
    (278.022, 0.3, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.311, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.2954, 5.6089e-02, 1.0947e-02, -6.0035e-03, 1.2929e-02, -5.9628e-03, 0.0, 0.0),
    3: (-41.469, 3.9438e-02, -3.7807e-02, 3.1934e-02, -2.9931e-02, 1.1395e-02, 0.0, 0.0),
    4: (-89.586, 4.7487e-02, -2.3035e-01, 5.0795e-01, -7.5015e-01, 6.7826e-01, -2.6174e-01, 0.0),
    5: (-89.917, 3.3128e-02, -4.1654e-01, 3.4254e-01, 2.5441e-01, -5.2822e-01, 1.6893e-01, 0.0),
    6: (-88.785, -5.7531e-02, -7.0974e-02, -1.1177e+00, 3.317e+00, -3.7772e+00, 1.4099e+00, 0.0),
    7: (-1.0004, 8.3186e-02, 3.6283e-02, -2.92e-01, 8.3032e-01, -8.488e-01, 2.886e-01, 0.0),
    8: (-28.039, -4.6352e-02, -1.9884e-02, 2.9701e-02, -1.116e-02, 2.0909e-03, -2.0278e-04, 8.003e-06),
    9: (-89.107, 4.0723e-02, -5.7746e-02, 2.9319e-02, -9.1666e-03, 1.7828e-03, -1.9521e-04, 8.9677e-06),
    10: (-1.0193, -4.5265e-02, 4.2475e-02, -2.6964e-02, 8.0071e-03, -1.2194e-03, 9.571e-05, -3.2661e-06),
    11: (-87.813, -6.5168e-02, 2.7245e-02, -7.7641e-03, 6.5382e-04, 7.6614e-05, -1.3232e-05, 4.4645e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9880373B2/embodiment-3")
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
