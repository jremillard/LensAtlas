"""US9864165B2/embodiment-8: miniature camera lens, 5 elements, 5.84 mm, f/2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.84 / 2.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.55, None),  # 1: stop
    (1.37, 0.781, (1.544, 55.9)),
    (7.581, 0.2, None),
    (10.873, 0.319, (1.65, 21.4)),
    (2.602, 0.418, None),  # 5
    (4.269, 0.314, (1.544, 55.9)),
    (6.96, 0.364, None),
    (-4.437, 0.3, (1.544, 55.9)),
    (-12.124, 0.428, None),
    (-2.761, 1.175, (1.65, 21.4)),  # 10
    (-5.835, 0.3, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.594, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-3.2453, 1.4504e-01, -5.6702e-02, 7.6761e-02, -7.3778e-02, 4.0345e-02, -7.7431e-03),
    3: (15.831, -1.1263e-01, 2.6673e-01, -4.2309e-01, 4.2589e-01, -2.2889e-01, 4.9554e-02),
    4: (83.153, -1.5594e-01, 5.1947e-01, -8.4859e-01, 9.4746e-01, -6.038e-01, 1.5535e-01),
    5: (6.8904, -7.4508e-02, 3.2424e-01, -2.6407e-01, 2.3224e-01, -1.4157e-01, 9.0573e-02),
    6: (-62.459, -2.7858e-02, 1.2896e-02, 1.6036e-01, -1.1333e-01, 2.0061e-02, 0.0),
    7: (-81.234, -1.0284e-01, 5.5645e-02, 8.7241e-02, 1.6876e-02, -3.0286e-02, 0.0),
    8: (-36.451, -1.0147e-01, -1.6754e-01, 2.6888e-01, -3.9705e-02, -6.7363e-02, 2.4832e-02),
    9: (89.797, 2.7167e-02, -1.2287e-01, 1.9895e-01, -1.2223e-01, 3.2143e-02, -3.2177e-03),
    10: (2.5949, -6.5458e-02, 2.9803e-02, -1.3041e-02, 9.5289e-03, -3.6212e-03, 5.5104e-04),
    11: (1.4648, -8.0871e-02, 2.7861e-02, -1.1087e-02, 3.0001e-03, -4.9739e-04, 3.1937e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9864165B2/embodiment-8")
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
