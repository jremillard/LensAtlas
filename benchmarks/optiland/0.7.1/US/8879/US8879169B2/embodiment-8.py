"""US8879169B2/embodiment-8: miniature camera lens, 3 elements, 2 mm, f/2.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2 / 2.85

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.031, None),  # 1: stop
    (0.792, 0.65, (1.53, 55.8)),
    (57.077, 0.13, None),
    (-0.794, 0.206, (1.633, 23.4)),
    (-1.429, 0.03, None),  # 5
    (1.482, 0.65, (1.544, 55.9)),
    (1.172, 0.2, None),
    (INF, 0.145, (1.517, 64.2)),
    (INF, 0.05, None),
    (INF, 0.4, (1.517, 64.2)),  # 10
    (INF, 0.057, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-13.054, 2.9823e+00, -1.7791e+01, 7.9989e+01, -1.4659e+02, -7.8028e+01, 0.0),
    3: (50.0, 9.5165e-01, -1.2035e+01, 8.7453e+01, -5.0239e+02, 8.0294e+02, 0.0),
    4: (-0.29843, 3.973e+00, -2.4227e+01, 1.2119e+02, -4.5802e+02, 1.506e+02, 0.0),
    5: (0.83553, 9.5886e-01, 8.4915e+00, -4.2504e+01, 7.4247e+01, -3.7314e+01, 0.0),
    6: (-76.482, -6.8174e-01, 2.4067e+00, -3.4505e+00, 4.2085e-01, 4.8911e+00, -3.9323e+00),
    7: (-11.844, -2.6805e-01, 2.6534e-01, -1.7624e-01, -6.4001e-02, 1.3671e-01, -6.3735e-02),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8879169B2/embodiment-8")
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
