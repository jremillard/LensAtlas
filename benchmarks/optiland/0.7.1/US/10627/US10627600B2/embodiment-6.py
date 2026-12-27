"""US10627600B2/embodiment-6: miniature camera lens, 7 elements, 3.78 mm, f/1.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.78 / 1.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.408, None),  # 1: stop
    (1.988, 0.449, (1.545, 56.1)),
    (4.626, 0.335, None),
    (22.755, 0.371, (1.544, 56)),
    (-5.503, 0.01, None),  # 5
    (15.707, 0.176, (1.669, 19.5)),
    (3.069, 0.259, None),
    (12.122, 0.615, (1.582, 30.2)),
    (-200.0, 0.338, None),
    (-4.669, 0.367, (1.544, 56)),  # 10
    (-1.345, 0.01, None),
    (2.514, 0.388, (1.529, 45.4)),
    (1.581, 0.797, None),
    (6.442, 0.25, (1.529, 45.4)),
    (1.619, 0.4, None),  # 15
    (INF, 0.145, (1.517, 64.2)),
    (INF, 0.233, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.27907, 3.5839e-03, 8.2366e-03, -6.993e-05, -5.5345e-05, 1.6061e-03, 0.0, 0.0),
    3: (-4.0539, -1.8347e-02, 4.0647e-03, 2.4374e-03, -6.2956e-04, 0.0, 0.0, 0.0),
    4: (-99.0, -1.2473e-01, -3.1275e-03, 2.9069e-02, -1.5475e-02, 0.0, 0.0, 0.0),
    5: (-54.022, -1.5415e-01, 2.4223e-02, 4.5444e-02, -4.5234e-02, 1.0699e-02, 0.0, 0.0),
    6: (44.111, -5.8483e-02, -2.6267e-02, -7.7551e-03, 6.625e-03, -4.3391e-03, 0.0, 0.0),
    7: (0.21739, -6.2453e-02, 4.71e-02, -1.0699e-01, 9.9089e-02, -4.1996e-02, 7.0488e-03, 0.0),
    8: (20.804, -9.3475e-02, 6.4009e-02, -3.2459e-02, 8.8334e-03, -1.0408e-03, 1.523e-04, 0.0),
    9: (99.0, -1.1261e-01, 6.3883e-02, -7.6367e-02, 5.4646e-02, -2.1374e-02, 3.3714e-03, 0.0),
    10: (1.2695, -1.182e-01, 3.0295e-01, -4.1615e-01, 3.0108e-01, -1.1932e-01, 2.4606e-02, -2.06e-03),
    11: (-1.6605, 4.551e-02, 5.5527e-02, -1.533e-01, 1.2084e-01, -4.3176e-02, 7.1003e-03, -3.9871e-04),
    12: (-38.652, 2.1726e-01, -3.0978e-01, 2.1136e-01, -9.8874e-02, 3.0801e-02, -5.8711e-03, 5.0342e-04),
    13: (-10.806, 9.5981e-02, -1.2295e-01, 6.2058e-02, -1.8744e-02, 3.3506e-03, -3.1894e-04, 1.2351e-05),
    14: (0.93738, -2.466e-01, 8.8154e-02, -1.4171e-02, 1.1257e-03, -3.552e-05, -2.0743e-07, 1.7497e-08),
    15: (-6.7497, -1.1707e-01, 3.7212e-02, -7.9554e-03, 1.3491e-03, -1.679e-04, 1.2324e-05, -3.7833e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10627600B2/embodiment-6")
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
