"""US8730590B1/embodiment-9: miniature camera lens, 4 elements, 2.44 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.44 / 2.1

ROWS = [  # radius, thickness, index
    (INF, -0.105, None),  # 1: stop
    (1.188, 0.489, 1.542),
    (4.516, 0.44, None),
    (-4.513, 0.221, 1.634),
    (-4.106, 0.11, None),  # 5
    (-0.95, 0.54, 1.535),
    (-1.079, 0.04, None),
    (1.146, 0.706, 1.535),
    (0.941, 0.5, None),
    (INF, 0.145, 1.517),  # 10
    (INF, 0.217, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-2.0368, 1.512e-01, 1.6886e-02, -3.9302e-01, 1.5001e+00, -2.4127e+00, 0.0, 0.0),
    3: (-30.0, -7.1369e-03, -1.6314e-01, -3.7279e-01, 9.5526e-01, -2.6331e+00, 0.0, 0.0),
    4: (-140.15, -5.1455e-01, -3.7514e-01, -3.1255e+00, 9.356e+00, -9.464e+00, 0.0, 0.0),
    5: (-30.0, 6.3608e-01, -1.9824e+00, 1.5546e+00, -1.4649e-02, -1.1237e-01, 0.0, 0.0),
    6: (-9.5185, 6.5776e-01, -6.5275e-01, -1.5906e+00, 3.4097e+00, -1.7632e+00, 0.0, 0.0),
    7: (-0.04856, 3.6287e-02, -1.3268e-01, 3.3465e-01, -8.473e-02, 6.7886e-02, 0.0, 0.0),
    8: (-8.2485, -1.064e-01, -4.835e-01, 9.5147e-01, -8.2222e-01, 3.8646e-01, -9.4181e-02, 9.2567e-03),
    9: (-3.4669, -1.3272e-01, -3.1436e-02, 1.1903e-01, -9.8991e-02, 4.1041e-02, -9.0401e-03, 8.5357e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8730590B1/embodiment-9")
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
            material=IdealMaterial(glass) if glass else "air",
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
