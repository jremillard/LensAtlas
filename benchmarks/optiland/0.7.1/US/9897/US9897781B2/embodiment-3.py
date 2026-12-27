"""US9897781B2/embodiment-3: miniature camera lens, 7 elements, 4.073 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 4.073 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (68.40133837, 1.716, (1.497, 81.61)),  # 1
    (9.932393935, 6.737, None),
    (-22.33719647, 2.122, (1.565, 58)),
    (6.774084101, 1.472, None),
    (15.49175359, 15.579, (1.607, 26.6)),  # 5
    (-19.20213905, 0.221, None),
    (INF, 0.76, None),  # 7: stop
    (12.15746159, 5.0, (1.565, 58)),
    (-12.83818398, 1.497, None),
    (-12.64589864, 1.377, (1.65, 21.4)),  # 10
    (13.08320588, 1.687, None),
    (14.37224366, 5.168, (1.565, 58)),
    (-16.54725972, 2.545, None),
    (8.065132104, 7.406, (1.565, 58)),
    (28.49003863, 1.0, None),  # 15
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.345, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (2.348889, -1.182208e-05, 5.426783e-07, 4.475908e-09, -4.161117e-11, -1.180298e-14, 9.639764e-18),
    4: (-2.36152, -1.03144e-04, -2.498537e-06, 8.661101e-09, 6.178067e-10, -2.782527e-14, 3.094953e-25),
    5: (-8.850587, 1.557048e-05, -2.674831e-06, -7.946457e-09, 8.051102e-10, 8.862199e-14, 2.275737e-25),
    6: (-6.936826, 1.80107e-05, 3.849728e-06, -7.518252e-08, 2.30965e-09, 8.176189e-15, 2.649399e-25),
    8: (-0.01750149, 7.687312e-06, 1.08974e-06, -3.507886e-08, -7.130409e-10, 6.310603e-22, 3.047631e-25),
    9: (0.1707057, 1.140726e-05, -1.033002e-06, -1.393543e-08, 1.793438e-10, 2.659169e-14, 2.811816e-25),
    10: (-0.9206934, 4.668289e-06, -3.982126e-06, 4.140777e-08, 2.559176e-09, 6.713022e-14, 3.366123e-25),
    11: (0.6722985, -2.163193e-04, 5.186734e-06, 4.27938e-08, 4.514768e-10, -7.876439e-14, 4.323412e-26),
    12: (-5.868891, 6.192281e-05, 2.222481e-06, 3.267713e-08, -5.157315e-10, -6.06302e-14, 1.688275e-16),
    13: (2.752487, -1.728445e-05, 4.484376e-06, 1.039445e-08, -4.43897e-12, 3.617237e-14, 4.231256e-17),
    14: (-1.041756, -1.15343e-04, 2.329331e-06, -3.188175e-08, -6.107938e-10, 5.78312e-15, -1.17573e-21),
    15: (9.040217, 9.109488e-04, -4.98955e-05, -3.584557e-07, 2.337844e-08, 2.494689e-22, 3.083166e-25),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9897781B2/embodiment-3")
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
