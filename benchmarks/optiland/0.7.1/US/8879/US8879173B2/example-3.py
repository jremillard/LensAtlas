"""US8879173B2/example-3: miniature camera lens, 4 elements, 3.93 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.93 / 2.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.311, 0.34, (1.6142, 26)),  # 1
    (1.394, 0.15, None),
    (INF, 0.0, None),  # 3: stop
    (1.171, 0.5, (1.5247, 56.2)),
    (-448.146, 1.125, None),  # 5
    (-0.564, 0.35, (1.6142, 26)),
    (-1.077, 0.02, None),
    (1.034, 0.86, (1.5247, 56.2)),
    (2.279, 0.28, None),
    (INF, 0.3, (1.5163, 64.1)),  # 10
    (INF, 1.19, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.498, -1.797e-01, 1.277e-02, 5.926e-02, -1.094e-01, -8.485e-03, 1.904e-01, -1.239e-01),
    2: (-6.792, -7.812e-02, -1.932e-01, 9.959e-02, 2.974e-01, 4.604e-02, -7.646e-01, 4.631e-01),
    4: (-3.15, 1.061e-01, -1.101e-02, 3.822e-02, 6.795e-02, -8.034e-02, -3.957e-02, 4.689e-01),
    5: (-3177.0, 5.913e-02, 9.353e-02, 2.253e-02, -1.251e-01, -7.006e-02, -7.831e-02, 9.236e-01),
    6: (-3.005, -3.025e-01, -9.499e-02, 1.924e-02, 4.319e-02, -3.088e-04, -3.308e-02, 6.897e-02),
    7: (-3.065, -1.119e-01, -2.037e-02, 1.041e-02, 1.549e-02, 9.212e-03, 2.063e-03, -3.528e-03),
    8: (-7.241, -5.166e-03, -1.886e-03, 3.678e-04, 8.219e-05, -3.132e-06, -4.627e-06, 3.669e-07),
    9: (-10.99, -1.009e-02, -9.874e-04, 5.96e-05, 1.283e-05, 2.616e-06, 6.416e-07, -2.415e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8879173B2/example-3")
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
