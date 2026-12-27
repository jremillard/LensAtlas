"""US9606327B2/embodiment-4: wide-angle lens, 6 elements, 1.54 mm, f/2.29. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 1.54 / 2.29

ROWS = [  # radius, thickness, (index, Abbe number)
    (50.0, 0.24, (1.544, 55.9)),  # 1
    (1.181, 0.293, None),
    (INF, 0.01, None),  # 3: stop
    (2.639, 0.22, (1.639, 23.5)),
    (2.774, 0.051, None),  # 5
    (-4.127, 0.465, (1.544, 55.9)),
    (-0.956, 0.035, None),
    (1.515, 0.773, (1.544, 55.9)),
    (-0.89, 0.038, None),
    (-0.668, 0.27, (1.639, 23.5)),  # 10
    (-2.156, 0.313, None),
    (1.328, 0.37, (1.639, 23.5)),
    (0.975, 0.35, None),
    (INF, 0.11, (1.517, 64.2)),
    (INF, 0.358, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-49.011, 5.6109e-01, -1.1316e+00, 2.091e+00, -2.4154e+00, 1.4816e+00, -3.3837e-01, 0.0),
    2: (-20.621, 2.3911e+00, -8.0896e+00, 2.8735e+01, -4.2951e+01, 0.0, 0.0, 0.0),
    4: (-48.339, -3.57e-01, -5.7842e+00, 2.1503e+01, -7.6304e+01, 0.0, 0.0, 0.0),
    5: (-64.255, 2.9359e-01, -3.8064e+00, 3.6669e+00, 1.5649e+01, -6.0684e+01, 0.0, 0.0),
    6: (-50.113, 7.1587e-01, -9.8477e-01, 4.7254e+00, -1.1835e+01, 8.9285e+00, 0.0, 0.0),
    7: (-1.007, -1.166e+00, 8.6446e+00, -3.9024e+01, 9.5133e+01, -8.2021e+01, 0.0, 0.0),
    8: (-51.447, 3.9804e-01, -9.2296e-01, 1.3404e+00, -6.0566e-01, 0.0, 0.0, 0.0),
    9: (-0.15388, 1.9103e+00, -6.9733e+00, 1.3533e+01, -1.3302e+01, 6.0578e+00, 0.0, 0.0),
    10: (-5.7723, 1.8678e+00, -7.0614e+00, 1.3428e+01, -1.6175e+01, 1.1544e+01, -3.5418e+00, 0.0),
    11: (-89.272, 9.6266e-01, -1.2389e+00, 4.3373e-01, 4.3077e-01, -4.4103e-01, 1.1234e-01, 0.0),
    12: (-2.3149, -3.0656e-01, -1.475e-01, 3.886e-01, -1.3541e-01, -1.205e-01, 1.0542e-01, -2.2817e-02),
    13: (-1.297, -4.6798e-01, 2.5699e-01, -6.2075e-02, -2.7441e-02, 2.7972e-02, -9.7056e-03, 1.3088e-03),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9606327B2/embodiment-4")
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
