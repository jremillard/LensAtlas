"""US9557524B2/embodiment-4: miniature camera lens, 5 elements, 6.04 mm, f/2.87. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 6.04 / 2.87

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.2611, 0.813, (1.64, 23.3)),  # 1
    (2.48667, 0.334, None),
    (INF, 0.15, None),  # 3: stop
    (-47.3934, 1.006, (1.544, 55.9)),
    (-2.60018, 1.17, None),  # 5
    (-3.382, 0.992, (1.544, 55.9)),
    (-2.12963, 0.475, None),
    (-0.84334, 0.959, (1.634, 23.8)),
    (-1.96392, 0.05, None),
    (2.71917, 1.939, (1.544, 55.9)),  # 10
    (-29.6964, 2.0, None),
    (INF, 0.3, (1.516, 64.1)),
    (INF, 1.494, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.52311, -1.72755e-04, -4.03855e-04, 1.8008e-04, 1.62688e-04, 0.0, 0.0),
    2: (3.1769, -1.44517e-02, -2.07054e-02, 1.26644e-02, -7.11193e-03, 0.0, 0.0),
    4: (-90.0, -2.91633e-02, -1.10654e-02, 4.3509e-03, -6.8727e-03, 3.91678e-03, 0.0),
    5: (0.806692, -2.13342e-02, -4.06166e-03, -2.18997e-04, -5.7862e-04, -8.98896e-05, 2.76678e-06),
    6: (0.763452, -1.40298e-02, 1.89814e-04, -5.57783e-04, 2.03804e-04, 0.0, 0.0),
    7: (-0.173187, -5.12916e-03, -1.48602e-03, 2.2579e-04, -2.36862e-05, 0.0, 0.0),
    8: (-1.83378, -3.9678e-02, 1.00386e-02, -8.05941e-04, 0.0, 0.0, 0.0),
    9: (-0.982589, 1.21072e-02, -1.14956e-03, 1.99197e-04, 8.79146e-06, -3.5968e-06, 1.63187e-07),
    10: (-8.10013, -2.19741e-03, 3.51887e-04, -1.81e-04, 1.91822e-05, -8.81348e-07, 0.0),
    11: (-77.1259, 1.59275e-03, -4.7357e-04, -4.26605e-05, 6.41126e-06, -2.75483e-07, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9557524B2/embodiment-4")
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
