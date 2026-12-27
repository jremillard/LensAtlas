"""US9435985B2/embodiment-2: wide-angle lens, 5 elements, 2.82 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.82 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.857, 0.42, (1.535, 55.7)),  # 1
    (6.363, 0.626, None),
    (INF, 0.084, None),  # 3: stop
    (-82.095, 0.467, (1.544, 55.9)),
    (-1.699, 0.355, None),  # 5
    (-1.648, 0.269, (1.639, 23.5)),
    (-21.165, 0.05, None),
    (-6.605, 1.075, (1.535, 55.7)),
    (-0.867, 0.213, None),
    (1.871, 0.5, (1.53, 55.8)),  # 10
    (0.772, 0.7, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.406, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-3.5326, 7.2831e-02, -2.165e-02, -9.3211e-03, 5.2944e-02, -3.2865e-02, 7.1986e-03, 0.0),
    2: (-90.0, 2.127e-01, -4.4583e-01, 8.5458e-01, -7.8691e-01, 3.6466e-01, -6.9581e-02, 0.0),
    4: (-90.0, -1.9542e-01, -1.7465e-01, -1.1833e+00, 8.9591e-01, -7.1247e+00, 0.0, 0.0),
    5: (3.7832, -2.7976e-01, 3.2104e-01, -1.9896e+00, 4.4961e+00, -4.8137e+00, 0.0, 0.0),
    6: (-1.6899, -6.4526e-01, 2.389e-01, 9.1167e-02, 2.4908e-01, -2.9487e-02, 0.0, 0.0),
    7: (70.055, -2.9114e-01, 2.9781e-02, 3.2705e-01, -3.2541e-01, 9.6329e-02, 0.0, 0.0),
    8: (29.276, 8.3313e-02, -4.6454e-01, 9.3347e-01, -1.0426e+00, 7.2649e-01, -2.9637e-01, 5.4594e-02),
    9: (-1.9108, -7.5339e-02, 4.8902e-02, -3.4302e-02, 3.0356e-03, 1.7424e-02, -5.6647e-03, 0.0),
    10: (-17.673, -1.2019e-02, -5.0298e-02, 3.6637e-02, -1.2367e-02, 2.3184e-03, -2.3035e-04, 9.4367e-06),
    11: (-3.4643, -6.644e-02, 2.1197e-02, -5.9305e-03, 1.1258e-03, -1.2741e-04, 7.8029e-06, -2.0127e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9435985B2/embodiment-2")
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
