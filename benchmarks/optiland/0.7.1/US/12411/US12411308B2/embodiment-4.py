"""US12411308B2/embodiment-4: wide-angle lens, 6 elements, 1.63 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 1.63 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (-11.185, 1.689, (1.544, 56)),  # 1
    (2.186, 1.507, None),
    (-15.275, 2.929, (1.661, 20.4)),
    (-7.742, 0.439, None),
    (INF, 0.218, None),  # 5: stop
    (-4.1, 0.909, (1.773, 49.6)),
    (-2.469, 0.093, None),
    (3.443, 1.635, (1.544, 56)),
    (-2.548, 0.097, None),
    (-3.197, 0.528, (1.661, 20.4)),  # 10
    (2.982, 0.1, None),
    (3.144, 1.595, (1.544, 56)),
    (-10.264, 0.334, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 1.24, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 4.9727e-03, -2.2374e-04, 6.4865e-06, -9.0668e-08, 1.764e-10, 6.8234e-12),
    2: (0.0, -1.1483e-03, -1.198e-03, 1.3153e-03, -2.5137e-04, -1.8944e-06, -7.0882e-07),
    3: (0.0, -1.3516e-02, 2.5645e-04, 6.3664e-05, 2.0044e-05, -3.3125e-06, 3.5748e-07),
    4: (0.0, 1.1132e-02, 6.1876e-03, 1.9481e-03, -5.9241e-03, 5.7376e-03, -1.3848e-03),
    8: (0.0, -2.5656e-03, 1.303e-03, -5.2569e-04, 8.836e-05, -1.6561e-05, -1.0467e-05),
    9: (0.0, -3.6569e-03, 8.0258e-04, 2.9238e-04, -2.4644e-05, -1.5776e-05, 5.851e-07),
    10: (0.0, -1.5895e-02, -1.5669e-03, 1.2168e-03, -3.7971e-04, 1.1025e-05, 2.0975e-05),
    11: (0.0, -1.8696e-02, 3.0348e-03, 3.4769e-04, -1.9837e-04, -1.6772e-06, 9.3389e-07),
    12: (0.0, -1.4572e-02, 5.5254e-03, -8.2186e-04, 5.1995e-05, 1.7466e-06, 3.8029e-08),
    13: (0.0, 6.5642e-03, 3.558e-03, -3.3664e-04, -1.1634e-04, 1.5802e-05, 5.5785e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12411308B2/embodiment-4")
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
