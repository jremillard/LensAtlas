"""US10306031B2/embodiment-1: miniature camera lens, 4 elements, 8.61 mm, f/2.69. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 8.61 / 2.69

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.525, None),  # 1: stop
    (2.398, 1.8, (1.545, 56.1)),
    (100.0, 0.212, None),
    (-3.126, 0.405, (1.66, 20.4)),
    (163.427, 0.432, None),  # 5
    (6.142, 0.776, (1.66, 20.4)),
    (-4.463, 0.212, None),
    (-1.292, 0.352, (1.642, 22.5)),
    (-2.304, 3.8, None),
    (INF, 0.21, (1.517, 64.2)),  # 10
    (INF, 0.611, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.39766, -4.9458e-04, 1.3993e-03, -2.4923e-03, 9.2391e-04, -2.1182e-04, 0.0, 0.0),
    3: (-90.0, 3.3713e-02, -2.9513e-02, -1.0872e-02, 1.214e-02, -3.5758e-03, 3.6449e-04, 0.0),
    4: (-0.1997, 1.9467e-01, -1.5772e-01, 1.0809e-01, -4.7836e-02, 1.2697e-02, -1.5337e-03, 0.0),
    5: (90.0, 1.1646e-01, -8.2102e-02, 2.9476e-02, 4.3476e-02, -4.0679e-02, 1.2412e-02, 0.0),
    6: (-16.777, -7.8649e-02, 1.6131e-03, -7.3479e-02, 8.5714e-02, -5.4518e-02, 1.5557e-02, 0.0),
    7: (6.0454, -7.6269e-02, 3.0657e-02, -7.1273e-02, 7.1082e-02, -3.2926e-02, 6.7068e-03, 0.0),
    8: (-0.50417, 9.879e-02, 4.0071e-02, -1.1416e-01, 1.0854e-01, -5.819e-02, 1.8614e-02, -2.5615e-03),
    9: (0.57788, 1.0138e-01, 9.0112e-03, -4.3024e-02, 3.181e-02, -1.4439e-02, 4.0367e-03, -4.9392e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10306031B2/embodiment-1")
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
