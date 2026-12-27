"""US11668898B2/embodiment-7: wide-angle lens, 5 elements, 2.75 mm, f/2.23. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 2
EPD = 2.75 / 2.23

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.323, None),  # 1
    (INF, -0.045, None),  # 2: stop
    (2.204, 0.429, (1.545, 56.1)),
    (9.194, 0.01, None),
    (INF, 0.178, None),  # 5
    (-77.738, 0.568, (1.545, 56.1)),
    (-1.769, -0.31, None),
    (INF, 0.623, None),
    (-0.594, 0.25, (1.669, 19.5)),
    (-1.164, 0.03, None),  # 10
    (1.628, 0.618, (1.566, 37.4)),
    (200.0, 0.216, None),
    (1.101, 0.414, (1.534, 55.9)),
    (0.828, 0.468, None),
    (INF, 0.21, (1.517, 64.2)),  # 15
    (INF, 0.419, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    3: (-0.49617, -6.2152e-02, -1.3236e-01, 1.7683e-01, -5.2984e-01, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (11.557, -1.9493e-01, -3.1337e-01, 2.9483e-01, -1.1329e+00, 1.0335e+00, 0.0, 0.0, 0.0, 0.0),
    6: (-70.426, -2.3349e-01, -2.9696e-01, -9.5374e-03, -1.5793e+00, 1.8684e+00, 0.0, 0.0, 0.0, 0.0),
    7: (0.92614, -1.1193e-01, -3.4254e-01, 7.2539e-01, -2.2585e+00, 4.5156e+00, -4.2567e+00, 1.4985e+00, 0.0, 0.0),
    9: (-0.93653, 6.0116e-01, -9.3103e-01, -1.7956e+00, 1.1641e+01, -2.1265e+01, 1.8933e+01, -8.2779e+00, 1.4012e+00, 0.0),
    10: (-0.85734, 1.6254e-01, -7.8611e-01, 1.6377e+00, -2.012e+00, 2.2589e+00, -2.1138e+00, 1.1576e+00, -2.5179e-01, 0.0),
    11: (-1.112, -1.6296e-01, 4.8686e-02, -2.8157e-02, -2.1166e-02, 4.5356e-02, -3.1266e-02, 9.0227e-03, -8.7833e-04, 0.0),
    12: (90.0, 2.4201e-01, -2.7816e-01, 1.1701e-01, 1.2036e-03, -2.7236e-02, 1.383e-02, -3.2347e-03, 3.6766e-04, -1.6149e-05),
    13: (-1.0552, -4.3708e-01, 1.0473e-01, 1.3058e-01, -1.9696e-01, 1.2043e-01, -3.9533e-02, 7.2837e-03, -7.1236e-04, 2.8888e-05),
    14: (-1.9045, -3.7268e-01, 2.981e-01, -1.7608e-01, 7.2609e-02, -2.0796e-02, 4.0878e-03, -5.2638e-04, 3.9702e-05, -1.315e-06),
}  # fmt: skip

ELEMENTS = {1: 3, 2: 6, 3: 9, 4: 11, 5: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11668898B2/embodiment-7")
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
