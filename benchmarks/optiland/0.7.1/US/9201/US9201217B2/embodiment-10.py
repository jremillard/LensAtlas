"""US9201217B2/embodiment-10: miniature camera lens, 5 elements, 3.56 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.56 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.21, None),  # 1: stop
    (1.4475, 0.48, (1.546, 55.9)),
    (7.0, 0.137, None),
    (16.9199, 0.28, (1.633, 23.6)),
    (2.5799, 0.18, None),  # 5
    (8.5806, 0.42, (1.546, 55.9)),
    (-5.9082, 0.46, None),
    (-4.7184, 0.76, (1.546, 55.9)),
    (-0.7928, 0.38, None),
    (-0.5002, 0.59, (1.535, 55.7)),  # 10
    (-1.8828, 0.1, None),
    (INF, 0.21, (1.517, 64)),
    (INF, 0.48, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    2: (0.0464, 1.369e-02, 3.2708e-02, -1.0823e-02, 1.118e-01, -1.678e-01, 1.0229e-01, 0.0, 0.0),
    3: (36.4037, -5.5337e-02, 1.9968e-01, -4.3491e-01, 5.4294e-01, -3.2304e-01, -4.3017e-01, 0.0, 0.0),
    4: (-64.2821, -1.8439e-01, 4.0673e-01, -6.9615e-01, 4.4013e-01, -2.3518e-01, -4.3963e-01, 0.0, 0.0),
    5: (-31.432, 1.9262e-02, 1.1964e-01, -2.0469e-01, 4.577e-01, -7.7414e-01, 3.6947e-01, 0.0, 0.0),
    6: (4.6332, -2.3439e-01, 1.2647e-01, 8.9268e-02, -8.7845e-01, 2.1237e+00, -1.5074e+00, 0.0, 0.0),
    7: (-90.0, -2.3636e-01, 1.3871e-01, -1.1833e-01, -9.5347e-02, 2.9499e-01, -1.041e-01, 0.0, 0.0),
    8: (0.9863, -2.3214e-01, 1.4357e-01, 2.4713e-02, 5.1261e-02, -3.4915e-01, 3.3304e-01, -1.027709e-01, 0.0),
    9: (-2.6785, -1.6086e-01, 1.6605e-01, -1.6808e-02, -2.889e-02, -5.381e-03, 6.7406e-03, -8.6287e-04, 0.0),
    10: (-2.5528, 2.3856e-01, -7.5314e-02, -1.225e-01, 1.0596e-01, -3.43e-03, -2.8679e-02, 1.2149e-02, -1.5369e-03),
    11: (-26.0468, 2.207e-01, -1.6735e-01, 5.8151e-02, -9.6868e-03, 2.3421e-04, 1.5798e-04, -2.1537e-05, 9.07e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9201217B2/embodiment-10")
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
