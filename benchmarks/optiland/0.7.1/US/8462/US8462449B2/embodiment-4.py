"""US8462449B2/embodiment-4: miniature camera lens, 3 elements, 4.37 mm, f/2.95. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.37 / 2.95

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.13, None),  # 1: stop
    (1.77207, 0.607, (1.487, 70.4)),
    (12.8996, 0.671, None),
    (-0.53365, 0.288, (1.634, 23.8)),
    (-0.82736, 0.05, None),  # 5
    (3.5549, 1.1, (1.544, 55.9)),
    (-4.8587, 1.4, None),
    (INF, 0.7, (1.517, 64.2)),
    (INF, 1.3, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-8.99058, 1.6568e-01, -1.7563e-01, 1.33735e-01, -1.00271e-01, -2.37057e-02),
    3: (131.889, -7.55882e-02, -2.07759e-01, 1.96559e-01, -1.96444e-01, 0.0),
    4: (-1.22197, 8.99769e-02, -6.06304e-02, 3.90195e-01, -9.84879e-02, -2.20814e-01),
    5: (-1.35553, -4.97502e-02, 3.14918e-01, -7.53205e-02, 3.9259e-02, -3.76787e-02),
    6: (-73.8999, -1.19814e-02, 5.29529e-03, -1.42514e-03, 3.04293e-04, -4.24574e-05),
    7: (-1.0, -1.34324e-02, 3.96181e-04, 6.52057e-05, -5.64498e-05, -2.22587e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8462449B2/embodiment-4")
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
