"""US8441745B2/embodiment-5: miniature camera lens, 4 elements, 1.31 mm, f/2.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 1.31 / 2.7

ROWS = [  # radius, thickness, (index, Abbe number)
    (-5.6529, 0.644, (1.544, 55.9)),  # 1
    (6.258, 0.367, None),
    (INF, 0.055, None),  # 3: stop
    (-0.93513, 0.365, (1.544, 55.9)),
    (-0.98513, 0.035, None),  # 5
    (1.21456, 0.787, (1.544, 55.9)),
    (-0.52064, 0.176, None),
    (-0.3178, 0.276, (1.65, 21.4)),
    (-0.66379, 0.4, None),
    (INF, 0.4, (1.516, 64.1)),  # 10
    (INF, 0.402, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-1.0, 3.4029e-01, -2.67343e-01, 1.76741e-01, -4.85097e-02, 0.0, 0.0),
    2: (-36.7935, 9.61744e-01, -1.618e+00, 4.1807e+00, -6.61421e+00, 0.0, 0.0),
    4: (2.7898, 2.0382e-02, -3.91866e+00, 6.74814e+01, -5.82105e+02, 5.17264e-06, 2.10649e-06),
    5: (1.83351, -1.68158e+00, 1.35945e+01, -5.04388e+01, 5.96977e+01, 2.04408e-06, 2.10756e-06),
    6: (-39.5469, 4.92033e-01, -5.66676e-01, 8.23936e-01, -2.48604e-01, 0.0, 0.0),
    7: (-3.18456, -7.80398e-01, 1.6281e+00, -5.90968e-01, 9.34098e-01, 0.0, 0.0),
    8: (-2.03504, 6.1285e-01, -8.22225e-01, 1.10562e+00, -7.29867e-01, 0.0, 0.0),
    9: (-2.57273, 1.11177e+00, -1.22492e+00, 7.40234e-01, -2.51425e-01, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8441745B2/embodiment-5")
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
