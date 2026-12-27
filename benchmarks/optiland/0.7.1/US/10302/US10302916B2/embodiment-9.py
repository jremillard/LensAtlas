"""US10302916B2/embodiment-9: miniature camera lens, 4 elements, 3.26 mm, f/1.28. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.26 / 1.28

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.132, None),  # 1: stop
    (3.065, 0.929, (1.548, 40.4)),
    (-6.693, 0.085, None),
    (INF, 0.494, None),
    (-3.262, 0.29, (1.615, 23.8)),  # 5
    (-4.0, 0.405, None),
    (-0.941, 0.453, (1.647, 19.5)),
    (-1.222, -0.435, None),
    (INF, 0.535, None),
    (1.407, 0.912, (1.647, 19.5)),  # 10
    (1.711, 1.0, None),
    (INF, 0.3, (1.51, 64.2)),
    (INF, 0.198, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-13.018, 4.3644e-02, -3.2612e-02, -1.5547e-02, 2.134e-02, -8.3554e-03, 1.4504e-09, 0.0),
    3: (4.2729, -1.7612e-02, -4.0588e-02, 2.6764e-02, -1.0547e-02, 1.1629e-03, 3.0507e-10, 0.0),
    5: (-4.1958, 7.7581e-02, -2.8055e-01, 3.7566e-01, -3.1834e-01, 1.3723e-01, -2.2849e-02, 0.0),
    6: (-18.002, 1.5602e-01, -1.9696e-01, 9.7083e-02, 4.9543e-02, -1.1049e-01, 5.6059e-02, -9.2753e-03),
    7: (-1.0708, 5.3748e-01, -7.1871e-01, 6.3762e-01, -3.1894e-01, 8.7598e-02, -1.0783e-02, 1.644e-04),
    8: (-0.49083, 1.8909e-01, -3.3642e-01, 5.4769e-01, -5.5738e-01, 3.3596e-01, -1.0072e-01, 1.1588e-02),
    10: (-1.7259, -1.4341e-01, 8.305e-02, -3.4002e-02, 7.2786e-03, -1.4967e-04, -2.0217e-04, 2.29e-05),
    11: (-1.4714, -1.1378e-01, 5.3162e-02, -2.2957e-02, 6.3752e-03, -9.6665e-04, 6.6205e-05, -1.3484e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10302916B2/embodiment-9")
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
