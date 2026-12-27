"""US8717688B2/embodiment-2: miniature camera lens, 5 elements, 3.02 mm, f/2.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.02 / 2.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.124, None),  # 1: stop
    (1.341, 0.511, (1.544, 55.9)),
    (-33.327, 0.164, None),
    (-1.662, 0.303, (1.64, 23.3)),
    (-11.44, 0.136, None),  # 5
    (1.777, 0.336, (1.544, 55.9)),
    (17.228, 0.395, None),
    (-1.052, 0.324, (1.544, 55.9)),
    (-1.347, 0.221, None),
    (1.421, 0.605, (1.535, 56.3)),  # 10
    (1.031, 0.4, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.256, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-1.2985, 2.3562e-02, 1.7782e-01, -1.2287e+00, 2.9289e+00, -4.0865e+00, 1.3267e+00),
    3: (-1.0, -1.272e-01, -2.6463e-01, 2.7408e-01, -1.4207e+00, 2.2039e+00, -1.1188e+00),
    4: (-2.291, 6.109e-02, 7.9998e-02, -7.1756e-01, 9.3992e-01, 7.3491e-01, -7.7107e-01),
    5: (20.0, -3.9019e-02, 5.6343e-01, -8.3748e-01, -6.8154e-02, 1.7674e+00, -1.2359e+00),
    6: (-8.4154, -2.0099e-01, 4.3412e-01, -1.7009e+00, 4.0855e+00, -7.1344e+00, 4.1877e+00),
    7: (19.918, -8.0892e-02, -3.6222e-01, 1.1821e+00, -1.8945e+00, 9.6277e-01, 4.4738e-02),
    8: (-1.4139, 7.1487e-03, -4.1699e-01, 5.2475e-01, 9.5544e-01, -1.4931e+00, 5.0161e-01),
    9: (-2.4979, -2.9799e-01, 5.5441e-01, -9.7952e-01, 1.3886e+00, -9.0408e-01, 2.049e-01),
    10: (-13.4, -1.7791e-01, 1.5728e-03, 9.1437e-02, -8.8952e-02, 3.4909e-02, -4.7073e-03),
    11: (-4.3969, -1.6704e-01, 1.3155e-01, -8.3474e-02, 3.2133e-02, -7.1609e-03, 6.8408e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8717688B2/embodiment-2")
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
