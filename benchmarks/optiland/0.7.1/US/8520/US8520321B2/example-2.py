"""US8520321B2/example-2: miniature camera lens, 4 elements, 3.679 mm, f/2.47. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.679 / 2.47

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.1, None),  # 1: stop
    (1.91786, 0.693, (1.535, 56.3)),
    (-3.01622, 0.04, None),
    (-11.2641, 0.415, (1.614, 25.6)),
    (2.59111, 0.637, None),  # 5
    (-4.85985, 0.75, (1.535, 56.3)),
    (-1.06398, 0.218, None),
    (24.60156, 0.543, (1.535, 56.3)),
    (1.07022, 0.24, None),
    (INF, 0.1, (1.52, 64.2)),  # 10
    (INF, 0.869, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A18
    2: (-0.203311, 0.0, -3.1173e-02, 0.0, -5.4654e-02, 0.0, 2.7609e-02, 0.0, -7.0669e-02, 0.0, 1.462e-03, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (3.98575, 0.0, -3.7506e-02, 0.0, 2.3093e-02, 0.0, 3.3673e-02, 0.0, -7.8325e-02, 0.0, 1.4505e-02, 0.0, 0.0, 0.0, 9.587e-03, 0.0, -9.12e-03),
    4: (10.0, -8.827e-03, -1.7127e-02, -1.262e-03, 1.4033e-02, 4.6066e-02, 7.7634e-02, -5.0937e-02, -1.6743e-02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (-0.144739, 1.1233e-02, -1.8959e-02, 6.6302e-02, -2.6322e-02, -3.7454e-02, 4.3008e-02, 3.4881e-02, -2.2098e-02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (0.08247, 7.727e-03, 6.6852e-02, -6.7341e-02, 1.2494e-02, 6.733e-03, -1.738e-03, 1.91e-03, -3.67e-03, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (-3.50499, -3.088e-03, -6.4641e-02, 8.7165e-02, -1.21029e-01, 6.9815e-02, -1.214e-03, 8.789e-03, -7.185e-03, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    8: (-10.0, -3.0499e-02, -1.88817e-01, 7.4302e-02, -8.988e-03, 1.6392e-02, 6.76e-04, -4.966e-03, 1.088e-03, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (-6.73116, 3.7072e-02, -2.38265e-01, 1.77311e-01, -4.5915e-02, -1.1896e-02, 9.199e-03, -1.165e-03, -1.63e-04, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8520321B2/example-2")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        number = first + i - 1  # in the lens
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
