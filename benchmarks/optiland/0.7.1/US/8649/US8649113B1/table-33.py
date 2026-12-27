"""US8649113B1/table-33: miniature camera lens, 5 elements, 3.22 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.22 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.105, None),  # 1: stop
    (1.707, 0.23, (1.542, 62.9)),
    (1.234, 0.05, None),
    (1.435, 0.635, (1.544, 55.9)),
    (-25.12, 0.194, None),  # 5
    (32.147, 0.35, (1.634, 23.8)),
    (3.914, 0.309, None),
    (-3.659, 0.753, (1.544, 55.9)),
    (-0.694, 0.05, None),
    (4.833, 0.442, (1.535, 56.3)),  # 10
    (0.675, 0.7, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.473, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-13.438, 1.8962e-01, -4.3718e-01, 6.7596e-01, -7.8876e-01, 3.9825e-01, -3.2414e-02),
    3: (-1.6377, -2.7326e-01, 3.9845e-01, -8.1425e-01, 6.8054e-01, -3.1277e-01, 1.1884e-01),
    4: (-3.9236, -5.4267e-02, 6.1122e-02, -9.4529e-03, -7.4291e-01, 9.8129e-01, -3.3914e-01),
    5: (-50.0, -2.2089e-01, -7.4572e-02, 2.4927e-01, -5.2114e-01, 5.6979e-01, -2.5868e-01),
    6: (-1.0, -3.881e-01, -3.1866e-02, -1.0783e-01, 7.4866e-01, -5.0933e-01, 0.0),
    7: (-33.945, -8.8513e-02, -5.1064e-02, 1.5863e-01, -7.3779e-02, 4.6605e-03, 0.0),
    8: (-0.3525, 4.1149e-02, 9.8659e-02, -2.5003e-01, 2.4539e-01, -1.1291e-01, 1.9543e-02),
    9: (-3.8853, -1.9774e-01, 2.193e-01, -1.6975e-01, 6.7535e-02, 6.1182e-03, -6.016e-03),
    10: (-2.6656, -1.2852e-01, 7.1874e-04, 9.8668e-03, -6.4428e-04, -1.2778e-04, -8.7956e-06),
    11: (-5.2666, -8.7133e-02, 2.7582e-02, -7.6835e-03, 1.1928e-03, -8.5098e-05, 3.6807e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8649113B1/table-33")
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
