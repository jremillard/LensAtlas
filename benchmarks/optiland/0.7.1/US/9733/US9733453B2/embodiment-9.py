"""US9733453B2/embodiment-9: miniature camera lens, 6 elements, 4.56 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.56 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.27, None),  # 1: stop
    (2.183, 0.487, (1.603, 38)),
    (-60.896, 0.09, None),
    (12.01, 0.24, (1.639, 23.5)),
    (2.009, 0.23, None),  # 5
    (3.939, 0.552, (1.53, 55.8)),
    (-281.259, 0.536, None),
    (-298.01, 0.217, (1.639, 23.5)),
    (29.726, 0.409, None),
    (-1.418, 0.435, (1.535, 55.7)),  # 10
    (-1.464, 0.05, None),
    (1.371, 0.761, (1.535, 55.7)),
    (1.229, 0.672, None),
    (INF, 0.23, (1.517, 64.2)),
    (INF, 0.948, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.2088, 5.4657e-03, 4.3437e-03, -4.4485e-03, 4.101e-03, 4.0524e-03, -3.1892e-03, 0.0),
    3: (-30.0, 4.7005e-02, -3.2727e-02, 1.0472e-02, 1.2961e-02, -5.2942e-03, -6.436e-03, 0.0),
    4: (3.0, -4.2111e-02, 3.0003e-02, -1.8091e-02, 3.6563e-03, 5.0342e-03, -8.8982e-03, 0.0),
    5: (-7.7625, 1.9048e-02, 6.2526e-03, 2.584e-03, -4.0646e-04, -4.8408e-03, 2.6125e-03, 0.0),
    6: (-14.06, 1.2645e-02, -1.4595e-02, 5.0951e-03, -5.6803e-03, 1.3742e-03, 0.0, 0.0),
    7: (3.0, -1.9573e-02, -5.3597e-03, -4.7129e-03, -2.6812e-03, 9.6133e-04, 0.0, 0.0),
    8: (3.0, -1.4385e-01, 1.0448e-02, -4.1711e-03, 2.1783e-03, 2.3488e-03, 1.1832e-03, -7.393e-04),
    9: (-1.0, -1.2339e-01, -3.173e-03, 1.0595e-02, 1.0254e-03, -2.8302e-04, -1.8758e-05, 0.0),
    10: (-12.63, -7.2305e-02, 5.4311e-03, 1.2777e-02, -2.1395e-03, -7.646e-04, -1.5578e-04, 6.2416e-05),
    11: (-0.80436, 5.9591e-03, 4.9476e-03, 3.4747e-03, 2.1862e-04, -1.6143e-04, -4.3444e-05, 7.0902e-06),
    12: (-7.6731, -6.3e-02, 1.5438e-02, -4.9922e-03, 1.3639e-03, -2.0326e-04, 1.5025e-05, -4.3907e-07),
    13: (-4.3849, -4.2085e-02, 8.49e-03, -1.5201e-03, 1.8489e-04, -1.4985e-05, 6.9267e-07, -1.2696e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9733453B2/embodiment-9")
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
