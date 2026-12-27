"""US10310223B2/embodiment-2: miniature camera lens, 6 elements, 8.61 mm, f/2.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 8.61 / 2.06

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.74, None),  # 1: stop
    (3.262, 2.072, (1.544, 55.9)),
    (-37.805, 0.221, None),
    (-7.027, 0.643, (1.583, 30.2)),
    (-3.826, 0.1, None),  # 5
    (122.57, 1.184, (1.66, 20.4)),
    (2.273, 0.736, None),
    (-71.824, 1.181, (1.639, 23.3)),
    (-8.178, 0.334, None),
    (6.632, 0.927, (1.544, 55.9)),  # 10
    (15.095, 1.384, None),
    (-5.816, 0.35, (1.515, 56.5)),
    (-46.555, 0.3, None),
    (INF, 0.25, (1.517, 64.2)),
    (INF, 0.24, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.031257, -2.8001e-05, -6.5218e-05, 2.2454e-05, -6.8038e-06, 3.8956e-07, 0.0, 0.0),
    3: (90.0, -3.5479e-03, 2.9064e-03, -1.3773e-03, 3.1348e-04, -2.4286e-05, 0.0, 0.0),
    4: (-60.07, -1.444e-02, 1.837e-02, -9.0414e-03, 2.4589e-03, -3.3823e-04, 1.8876e-05, 0.0),
    5: (-20.175, 2.7965e-02, -5.5236e-03, 2.152e-03, -1.2847e-03, 3.5839e-04, -3.8723e-05, 0.0),
    6: (-90.0, 2.8689e-02, -2.2599e-02, 1.0025e-02, -3.4614e-03, 6.5223e-04, -5.4078e-05, 0.0),
    7: (-1.1379, -2.6713e-02, 1.2987e-02, -4.0285e-03, 7.4954e-04, -5.1977e-05, 0.0, 0.0),
    8: (-90.0, -7.532e-03, 3.5141e-03, -4.2878e-04, 1.8116e-05, 1.35e-05, 0.0, 0.0),
    9: (-90.0, -5.2412e-02, 3.3245e-02, -1.5927e-02, 4.6479e-03, -7.9699e-04, 7.1594e-05, -2.3265e-06),
    10: (-27.743, -3.7551e-02, 2.868e-02, -1.1324e-02, 2.1909e-03, -2.3979e-04, 1.3569e-05, -2.4975e-07),
    11: (-90.0, -2.0008e-02, 1.3945e-02, -2.5014e-03, -2.8245e-04, 1.4128e-04, -1.6771e-05, 6.7391e-07),
    12: (2.7534, -5.3672e-02, 3.1409e-02, -7.0359e-03, 9.3463e-04, -7.2032e-05, 2.9306e-06, -4.2257e-08),
    13: (-90.0, -4.7078e-02, 1.7479e-02, -3.3427e-03, 3.9573e-04, -3.0902e-05, 2.149e-06, -9.2542e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10310223B2/embodiment-2")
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
