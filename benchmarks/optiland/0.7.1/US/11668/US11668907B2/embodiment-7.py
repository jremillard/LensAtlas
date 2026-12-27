"""US11668907B2/embodiment-7: miniature camera lens, 6 elements, 7.25 mm, f/2.48. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 7.25 / 2.48

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.755, None),  # 1: stop
    (1.635, 1.17, (1.545, 56.1)),
    (16.94, 0.039, None),
    (5.592, 0.235, (1.669, 19.4)),
    (2.827, 0.931, None),  # 5
    (-7.925, 0.241, (1.544, 56)),
    (57.763, 0.024, None),
    (INF, 0.249, None),
    (-6.212, 0.24, (1.544, 56)),
    (9.394, 1.095, None),  # 10
    (-3.64, 0.515, (1.669, 19.4)),
    (-2.063, 0.03, None),
    (-1.996, 0.401, (1.544, 56)),
    (-4.2, 0.3, None),
    (INF, 0.11, (1.517, 64.2)),  # 15
    (INF, 0.403, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.36844, 2.3314e-03, 5.9974e-03, -1.409e-02, 1.7525e-02, -1.0527e-02, 3.2633e-03, -4.8013e-04, 0.0, 0.0),
    3: (0.0, -3.1527e-01, 6.8248e-01, -7.2267e-01, 4.0881e-01, -1.1804e-01, 1.2729e-02, 3.7468e-04, 0.0, 0.0),
    4: (0.0, -2.5517e-01, 5.1978e-01, -2.5433e-01, -3.4604e-01, 5.1174e-01, -2.4736e-01, 4.309e-02, 0.0, 0.0),
    5: (0.0, 3.735e-02, -3.5088e-02, 4.0137e-01, -9.0757e-01, 8.6168e-01, -3.581e-01, 5.1269e-02, 0.0, 0.0),
    6: (0.0, 2.7824e-01, -9.9341e-01, 2.0267e+00, -3.9513e+00, 4.6296e+00, -2.4015e+00, 0.0, 0.0, 0.0),
    7: (0.0, 3.2745e-01, -1.4018e+00, 1.9908e+00, -3.4377e+00, 4.2369e+00, -2.1204e+00, 0.0, 0.0, 0.0),
    9: (0.0, -2.3256e-03, -8.9828e-01, -1.0763e+00, 1.1402e+01, -4.0546e+01, 7.7329e+01, -7.1362e+01, 2.453e+01, 0.0),
    10: (0.0, 2.3849e-02, -4.5821e-01, 3.0061e-01, 9.6205e-01, -1.5336e+00, 9.8771e-01, -3.1664e-01, 0.0, 0.0),
    11: (0.0, 2.1613e-02, 2.1331e-02, -2.7058e-02, -3.8192e-02, 6.9396e-02, -3.9079e-02, 9.7223e-03, -9.1572e-04, 0.0),
    12: (0.0, 7.459e-02, -9.5775e-02, 1.1684e-01, -8.9828e-02, 3.9076e-02, -7.969e-03, 4.4068e-04, 3.7527e-05, 0.0),
    13: (0.0, 1.4698e-01, -3.1943e-01, 4.1576e-01, -2.7608e-01, 9.7065e-02, -1.3233e-02, -1.9575e-03, 8.8273e-04, -8.4905e-05),
    14: (0.0, 2.9428e-02, -1.3133e-01, 1.4831e-01, -8.3476e-02, 2.4991e-02, -3.1013e-03, -2.7621e-04, 1.2787e-04, -1.1081e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11668907B2/embodiment-7")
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
