"""US10495850B2/embodiment-8: miniature camera lens, 6 elements, 4.73 mm, f/2.23. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 4.73 / 2.23

ROWS = [  # radius, thickness, (index, Abbe number)
    (6.286, 0.6, (1.517, 64.2)),  # 1
    (3.009, 2.185, None),
    (4.108, 2.524, (1.729, 54.7)),
    (40.244, 0.117, None),
    (INF, 0.174, None),  # 5: stop
    (5.632, 0.4, (1.669, 19.5)),
    (2.594, 0.15, None),
    (4.264, 1.612, (1.544, 56)),
    (-4.773, 0.298, None),
    (2.059, 0.512, (1.544, 56)),  # 10
    (2.273, 1.28, None),
    (5.748, 0.46, (1.566, 37.4)),
    (2.266, 0.4, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.493, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    6: (-4.6044, -4.8102e-02, 1.7393e-02, -5.2919e-03, 0.0, 0.0, 0.0, 0.0),
    7: (-1.1393, -5.7643e-02, 1.5784e-02, 4.0256e-04, -1.6141e-03, 2.337e-04, 0.0, 0.0),
    8: (-27.764, 2.9891e-02, -2.6974e-02, 1.452e-02, -3.3966e-03, 3.122e-04, 0.0, 0.0),
    9: (1.7968, -4.4452e-02, 2.203e-02, -9.5881e-03, 2.9603e-03, -5.839e-04, 6.729e-05, 0.0),
    10: (-4.9741, 1.5737e-02, -1.3574e-02, 1.369e-03, 1.1532e-04, -8.0118e-05, 9.427e-06, 0.0),
    11: (-1.2329, 1.1586e-02, -1.5585e-02, 3.4599e-03, -2.6994e-04, -1.747e-05, 4.6989e-06, -2.5586e-07),
    12: (-2.1922, -1.1505e-01, 4.2848e-02, -1.4633e-02, 3.9492e-03, -6.3002e-04, 5.2142e-05, -1.7454e-06),
    13: (-8.9402, -5.0083e-02, 1.4411e-02, -3.7255e-03, 6.9296e-04, -7.9528e-05, 5.0859e-06, -1.3834e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10495850B2/embodiment-8")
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
