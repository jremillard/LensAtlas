"""US10908391B2/embodiment-8: miniature camera lens, 4 elements, 2.44 mm, f/1.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 800.0
STOP = 3
EPD = 2.44 / 1.12

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.759, 0.619, (1.617, 23.5)),  # 1
    (3.51, 0.105, None),
    (INF, 0.314, None),  # 3: stop
    (4.494, 0.416, (1.617, 23.5)),
    (7.046, 0.29, None),  # 5
    (-2.227, 0.535, (1.617, 23.5)),
    (-1.229, 0.03, None),
    (1.245, 0.444, (1.617, 23.5)),
    (0.978, 0.6, None),
    (INF, 0.21, (1.508, 64.2)),  # 10
    (INF, 0.302, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-12.881, 2.3348e-01, -2.448e-01, 2.038e-01, -1.1895e-01, 4.3501e-02, -1.05e-02, 0.0),
    2: (-90.0, 1.9203e-01, -4.9061e-01, 7.5071e-01, -7.5333e-01, 3.8843e-01, -7.9403e-02, 0.0),
    4: (-4.8823, -7.181e-02, -1.4607e-01, 2.6852e-02, -6.3763e-02, 4.7698e-02, -7.7635e-03, 0.0),
    5: (-8.1405, 7.6502e-02, -3.1576e-01, 4.2808e-01, -5.5621e-01, 3.3548e-01, -7.3061e-02, 0.0),
    6: (-0.017544, 3.2432e-01, -4.6913e-01, 2.2019e-01, 6.4603e-01, -1.3503e+00, 9.2906e-01, -2.1884e-01),
    7: (-2.6419, -5.5264e-02, -4.2963e-02, 1.0586e-01, -3.6683e-02, -7.458e-02, 7.1589e-02, -1.636e-02),
    8: (-0.88281, -3.4017e-01, 1.8661e-01, -1.1299e-01, 6.0287e-02, -2.411e-02, 5.8607e-03, -5.9363e-04),
    9: (-1.0665, -3.8304e-01, 2.6189e-01, -1.4928e-01, 5.8434e-02, -1.4461e-02, 1.9232e-03, -9.6221e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10908391B2/embodiment-8")
    lens.surfaces.add(index=0, thickness=distance)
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


lens = build(ROWS, EPD, distance=OBJECT_DISTANCE)
out = {"f": value(lens.paraxial.f2())}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
