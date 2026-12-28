"""US9176300B2/embodiment-3: wide-angle lens, 6 elements, 1.9 mm, f/2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 1.9 / 2.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (17.697, 0.5, (1.53, 55.8)),  # 1
    (1.494, 1.951, None),
    (-4.914, 3.158, (1.583, 30.2)),
    (-4.435, 0.34, None),
    (INF, -0.24, None),  # 5: stop
    (2.181, 1.769, (1.53, 55.8)),
    (-4.448, 0.439, None),
    (-3.562, 0.5, (1.66, 22)),
    (3.267, 0.05, None),
    (2.773, 2.216, (1.53, 55.8)),  # 10
    (-2.328, 0.1, None),
    (-7.243, 0.4, (1.66, 22)),
    (46.413, 0.5, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 1.017, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (4.8781, 6.5268e-04, -9.5817e-06, -9.9844e-07, 2.8652e-07, 0.0, 0.0),
    2: (-0.84204, 6.8057e-03, 3.0941e-03, 1.1138e-04, -1.3744e-04, 0.0, 0.0),
    3: (4.7983, -7.9962e-03, -2.0039e-04, 1.8269e-04, 1.5542e-04, 0.0, 0.0),
    4: (1.5284, 5.5925e-03, 2.7696e-03, 2.3192e-04, -1.0052e-04, 0.0, 0.0),
    6: (0.34265, -1.555e-04, 1.8305e-03, -5.9627e-04, -1.7261e-03, 0.0, 0.0),
    7: (9.4372, -1.9412e-02, -1.5605e-05, 2.3953e-04, -8.1178e-04, 0.0, 0.0),
    8: (3.8198, -9.8789e-02, -2.7735e-02, 1.2696e-02, -1.5143e-02, 0.0, 0.0),
    9: (-17.042, -3.5401e-03, -8.7511e-03, 6.4451e-03, -1.6659e-03, 0.0, 0.0),
    10: (-8.9283, 2.9223e-02, -3.0702e-03, 4.8172e-04, -2.0118e-05, 0.0, 0.0),
    11: (0.059418, 1.5884e-02, -3.2916e-03, 1.0311e-03, 8.4316e-05, 0.0, 0.0),
    12: (5.7529, -4.3836e-02, -4.0971e-03, 5.2458e-04, -4.7541e-04, 2.6745e-04, -1.7561e-05),
    13: (-90.0, -4.3496e-02, 2.2665e-03, 1.2079e-03, -3.1196e-04, 1.1174e-04, -7.4617e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9176300B2/embodiment-3")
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
