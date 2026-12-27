"""US9606325B2/embodiment-6: miniature camera lens, 5 elements, 5.52 mm, f/2.84. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.52 / 2.84

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.337, None),  # 1: stop
    (1.547, 0.843, (1.544, 55.9)),
    (-7.334, 0.066, None),
    (5.814, 0.24, (1.639, 23.5)),
    (1.632, 0.465, None),  # 5
    (-3.215, 0.317, (1.544, 55.9)),
    (-4.239, 0.952, None),
    (-7.796, 0.7, (1.639, 23.5)),
    (-3.626, 0.456, None),
    (-19.117, 0.312, (1.544, 55.9)),  # 10
    (3.376, 0.55, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.335, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.28721, 1.0184e-02, 7.8349e-03, -1.3968e-02, 1.9277e-02, -9.4085e-03, 0.0),
    3: (5.8497, 8.7725e-02, -1.6052e-01, 2.2236e-01, -1.6233e-01, 3.6922e-02, 0.0),
    4: (-68.732, 3.0147e-02, -1.5718e-01, 3.1149e-01, -2.4023e-01, 3.8693e-02, 0.0),
    5: (-2.7553, 4.5891e-03, 1.0328e-01, -1.2642e-01, 4.6217e-01, -3.5228e-01, 0.0),
    6: (4.0611, 9.1563e-02, 2.8444e-03, 3.2476e-02, 2.2409e-01, -1.8834e-01, 0.0),
    7: (11.725, 9.8192e-02, 2.0467e-02, -5.5374e-03, 1.3219e-01, -8.3929e-02, 0.0),
    8: (27.791, -6.1571e-03, -3.5932e-02, 1.1515e-02, 5.3064e-04, 7.6584e-04, 0.0),
    9: (-7.253, -7.3604e-04, -5.1021e-02, 3.0502e-02, -9.6341e-03, 1.4114e-03, 0.0),
    10: (-72.365, -1.2505e-01, 2.724e-02, 1.4096e-02, -8.4589e-03, 1.2075e-03, 0.0),
    11: (-0.14295, -1.7601e-01, 7.815e-02, -2.4585e-02, 5.2912e-03, -8.1172e-04, 6.2335e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9606325B2/embodiment-6")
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
