"""US10649179B2/embodiment-9: wide-angle lens, 6 elements, 1.28 mm, f/2.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 1.28 / 2.25

ROWS = [  # radius, thickness, (index, Abbe number)
    (-3.979, 0.5, (1.511, 56.8)),  # 1
    (1.255, 0.674, None),
    (INF, -0.114, None),
    (1.533, 0.694, (1.566, 37.6)),
    (6.793, 0.214, None),  # 5
    (INF, 0.028, None),  # 6: stop
    (-96.454, 0.383, (1.544, 55.9)),
    (-1.517, 0.103, None),
    (1.926, 0.612, (1.544, 55.9)),
    (-1.204, 0.088, None),  # 10
    (-0.623, 0.27, (1.65, 21.5)),
    (-2.407, 0.17, None),
    (0.879, 0.643, (1.544, 55.9)),
    (1.06, 0.35, None),
    (INF, 0.11, (1.517, 64.2)),  # 15
    (INF, 0.211, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-2.2161, 1.0765e-01, -5.3886e-02, 1.9212e-02, -4.2945e-03, 5.4412e-04, -2.9473e-05, 0.0),
    2: (-6.3912, 3.6234e-01, -2.4889e-01, 1.7728e-01, -1.0074e-01, 4.0369e-02, -6.3272e-03, 0.0),
    4: (-2.9833, -5.909e-02, 7.6811e-02, -1.9567e-01, 7.9619e-02, 0.0, 0.0, 0.0),
    5: (-6.7319, 1.0696e-01, 2.6794e-01, -4.5708e-01, 7.8463e-01, -6.862e-01, 0.0, 0.0),
    7: (-1.0, -2.1092e-01, 1.6334e-01, -9.478e+00, 3.796e+01, -9.6128e+01, 0.0, 0.0),
    8: (0.011464, -8.3003e-01, 6.901e-01, -1.163e-01, -5.7777e+00, -2.6224e+00, 0.0, 0.0),
    9: (-1.5363, -6.722e-01, 1.1685e+00, -2.6917e+00, 7.7096e+00, -1.4479e+01, 9.5475e+00, 0.0),
    10: (-1.112, 3.5231e-01, -6.7029e+00, 3.2244e+01, -7.3799e+01, 8.0058e+01, -3.401e+01, 0.0),
    11: (-1.0948, 1.2395e+00, -5.9912e+00, 2.6757e+01, -6.4076e+01, 6.9828e+01, -2.8431e+01, 0.0),
    12: (-4.177, -4.3881e-01, 3.96e+00, -9.022e+00, 1.0389e+01, -6.6472e+00, 2.2493e+00, -3.1295e-01),
    13: (-8.2827, -5.5554e-01, 1.057e+00, -1.6404e+00, 1.7059e+00, -1.0822e+00, 3.7203e-01, -5.3444e-02),
    14: (-6.0488, -2.1922e-01, 2.5031e-01, -2.2128e-01, 1.2043e-01, -4.0859e-02, 7.5289e-03, -5.5371e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10649179B2/embodiment-9")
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
