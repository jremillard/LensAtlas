"""US9638893B2/embodiment-4: miniature camera lens, 3 elements, 2.222 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 600.0
STOP = 1
EPD = 2.222 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.01, None),  # 1: stop
    (1.487055626, 1.01, (1.515, 56.55)),
    (-1.505076076, 0.249, None),
    (-0.36069489, 0.2, (1.642, 22.46)),
    (-0.542912208, 0.04, None),  # 5
    (1.281652065, 0.81, (1.515, 56.55)),
    (1.424377095, 0.171, None),
    (INF, 0.21, (1.517, 64.13)),
    (INF, 0.493, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-0.8543668, -1.85237e-01, 6.648515e+00, -2.085146e+02, 3.454832e+03, -3.462627e+04, 2.134099e+05, -7.912456e+05, 1.618173e+06, -1.402923e+06),
    2: (-24.46993, 7.772577e-01, -2.85717e+00, 6.360286e+00, -6.175832e+00, 4.295691e+00, -4.845727e+01, 8.20877e+01, -1.060853e+05, 7.247224e+04),
    3: (-0.6700702, -3.738105e-01, 4.901229e-01, -3.404526e+00, 7.337168e+00, 4.321632e-01, -1.78202e+01, 1.46554e+01, -8.162442e+04, 5.742924e+04),
    4: (-0.8486171, 2.451188e+00, -3.336054e+00, 4.472075e+00, 1.447504e+00, -1.027384e+01, 8.85995e+00, 6.508666e-02, 1.109631e+04, -4.116041e+03),
    5: (-1.605246, 4.198877e-01, 1.352835e-01, -5.490369e-02, -9.314438e-02, -3.62637e-01, -2.980852e-01, 1.075243e+00, 7.046488e-01, -1.009718e-01),
    6: (-3.409242, -6.310128e-01, 2.702612e-01, 1.082885e+00, -2.564719e+00, -1.728103e+00, 8.389525e+00, -6.270638e+00, -8.589537e-02, 8.140552e-03),
    7: (-0.1524673, -4.013282e-01, 2.63578e-01, -1.689917e-01, 3.55049e-02, 1.36183e-02, -9.859487e-03, 1.518319e-03, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9638893B2/embodiment-4")
    lens.surfaces.add(index=0, thickness=distance)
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


lens = build(ROWS, EPD, distance=OBJECT_DISTANCE)
out = {"f": value(lens.paraxial.f2())}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
