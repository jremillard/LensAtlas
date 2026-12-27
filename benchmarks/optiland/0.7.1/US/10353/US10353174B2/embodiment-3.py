"""US10353174B2/embodiment-3: miniature camera lens, 4 elements, 0.877 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 0.877 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (28.07910799, 3.098, (1.565, 58)),  # 1
    (1.857944684, 5.966, None),
    (7.806440596, 9.863, (1.661, 20.4)),  # 3: stop
    (5.002381741, 0.055, None),
    (INF, -0.005, None),  # 5
    (4.127666152, 0.823, (1.565, 58)),
    (-2.643454474, 1.187, None),
    (-10.1156364, 1.58, (1.565, 58)),
    (-1.481884808, 0.45, None),
    (INF, 0.85, (1.517, 64.13)),  # 10
    (INF, 0.534, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-26.92627, -3.730245e-06, -2.878063e-07, 1.579614e-09, -2.485202e-12),
    2: (-1.8240297, 5.303109e-03, -8.798417e-05, 9.720279e-06, -8.190281e-07),
    4: (0.536112, 1.502348e-03, -9.985099e-05, 3.373301e-06, -7.729027e-08),
    5: (24.73554, 1.80407e-03, -3.955315e-02, 4.834148e-02, -5.60186e-02),
    6: (-6.571346, 6.025421e-03, -1.343825e-02, -6.536554e-03, 5.616476e-03),
    7: (-4.06847, -2.644356e-02, 4.915455e-03, -1.240711e-02, -2.086211e-03),
    8: (-51.0, -1.234871e-02, 1.964727e-02, -4.657142e-03, 3.812161e-04),
    9: (-3.057448, 3.05178e-05, 1.888134e-03, 2.346083e-03, -3.270525e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10353174B2/embodiment-3")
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
