"""US8649113B1/table-27: miniature camera lens, 5 elements, 2.91 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.91 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.02, None),  # 1: stop
    (2.674, 0.315, (1.544, 55.9)),
    (2.499, 0.04, None),
    (1.825, 0.571, (1.544, 55.9)),
    (-18.189, 0.252, None),  # 5
    (-56.866, 0.296, (1.634, 23.8)),
    (4.061, 0.302, None),
    (-2.255, 0.692, (1.544, 55.9)),
    (-0.865, 0.05, None),
    (2.349, 0.701, (1.535, 56.3)),  # 10
    (0.831, 0.7, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.185, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-31.936, 1.1162e-01, -4.2468e-01, 5.6983e-01, -8.1041e-01, 3.9794e-01, -3.2414e-02),
    3: (-1.4407, -3.7012e-01, -2.7624e-03, -3.2361e-01, 5.6868e-01, -2.9765e-01, 1.1884e-01),
    4: (-4.7833, -1.6558e-01, -9.1538e-02, 5.8324e-02, -4.8841e-01, 8.2299e-01, -3.3913e-01),
    5: (50.0, -1.3017e-01, -1.2298e-01, 1.1298e-01, -6.2331e-01, 6.7977e-01, -2.0547e-01),
    6: (50.0, -4.2215e-01, -1.1302e-01, -1.8857e-01, 6.6734e-01, -3.0024e-01, 0.0),
    7: (-32.279, -1.1991e-01, -1.048e-01, 1.6509e-01, -3.9646e-02, -1.3425e-02, 0.0),
    8: (-2.4102, 1.0836e-01, 3.3743e-02, -2.5927e-01, 2.6518e-01, -1.1312e-01, 1.4282e-02),
    9: (-2.4902, -1.81e-01, 2.0881e-01, -1.7202e-01, 6.9875e-02, 7.7178e-03, -6.1372e-03),
    10: (-24.488, -6.1605e-02, -1.3294e-03, 7.1151e-03, -1.1342e-03, -7.4951e-05, 1.9328e-05),
    11: (-4.2957, -7.6786e-02, 3.1736e-02, -9.649e-03, 1.6144e-03, -1.3022e-04, 3.4925e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8649113B1/table-27")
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
