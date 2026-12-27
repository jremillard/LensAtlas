"""US8724238B2/embodiment-2: miniature camera lens, 5 elements, 3.3 mm, f/2.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.3 / 2.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.219, None),  # 1: stop
    (1.218, 0.559, (1.544, 55.9)),
    (3.87, 0.187, None),
    (4.239, 0.269, (1.64, 23.3)),
    (1.59, 0.174, None),  # 5
    (-9.101, 0.42, (1.544, 55.9)),
    (-0.797, 0.133, None),
    (-0.759, 0.353, (1.64, 23.3)),
    (-0.955, 0.502, None),
    (-1.178, 0.468, (1.544, 55.9)),  # 10
    (-100.0, 0.4, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.25, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.20456, -1.546e-02, 1.6494e-01, -5.1284e-01, 8.9001e-01, -4.8148e-01, -2.5526e-01, 0.0),
    3: (0.88866, -1.304e-01, 2.0901e-03, 1.0798e-01, -8.3332e-01, 4.1093e-01, -5.8443e-01, 0.0),
    4: (-19.948, -6.3829e-01, 3.5671e-01, -1.1975e+00, 1.0998e+00, 4.5299e-01, -1.2299e+00, 0.0),
    5: (-0.7582, -4.14e-01, 4.0183e-01, -4.0609e-01, -2.6519e-01, 9.4071e-01, -1.2521e-01, 0.0),
    6: (-1.0, 1.3033e-03, 4.181e-01, -4.9192e-02, -4.3002e-01, -1.1977e+00, 3.4584e+00, -2.1947e+00),
    7: (-0.62686, 6.8617e-01, -1.5572e-01, 1.6489e-01, 3.0607e-01, -3.9631e-01, 1.3441e-01, -9.6026e-02),
    8: (-2.1066, 7.6756e-01, -8.191e-01, 8.5422e-01, -6.5787e-01, 1.3837e-01, 1.8414e-01, -1.2052e-01),
    9: (-1.0504, 3.748e-01, -2.0783e-01, 1.7345e-01, 4.4552e-02, -8.1843e-02, -4.4125e-02, 3.3285e-02),
    10: (-4.2417, -1.0517e-01, 1.0374e-01, -1.1506e-01, 5.634e-02, 2.9598e-02, -2.9806e-02, 6.1182e-03),
    11: (-1.0, -3.9781e-02, 2.3138e-02, -2.9215e-02, 1.3378e-02, -1.6316e-03, -5.7348e-04, 1.5341e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8724238B2/embodiment-2")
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
