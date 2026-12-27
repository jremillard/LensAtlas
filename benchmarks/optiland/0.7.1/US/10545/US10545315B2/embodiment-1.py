"""US10545315B2/embodiment-1: camera lens, 5 elements, 10.06 mm, f/2.53. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 10.06 / 2.53

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.808, None),  # 1: stop
    (2.68, 1.382, (1.545, 56.1)),
    (166.667, 0.151, None),
    (-10.027, 0.35, (1.661, 20.3)),
    (4.107, 0.619, None),  # 5
    (2.809, 1.145, (1.661, 20.3)),
    (11.097, 0.311, None),
    (25.535, 0.411, (1.66, 20.4)),
    (6.263, 1.249, None),
    (-3.247, 0.601, (1.535, 56.3)),  # 10
    (-5.639, 2.299, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.792, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.068143, -1.2797e-03, -1.3782e-04, -6.7307e-05, -1.1565e-04, 5.9405e-05, -1.0084e-05, 0.0),
    3: (99.0, 1.0353e-02, -8.5238e-03, 5.8963e-03, -2.3375e-03, 3.3548e-04, -1.0487e-05, 0.0),
    4: (18.08, 3.3283e-02, -1.5992e-02, 1.0155e-02, -3.9903e-03, 6.368e-04, -2.5252e-05, 0.0),
    5: (-9.4425, 3.2409e-02, -5.4476e-03, 4.5472e-03, -1.2916e-03, -1.5843e-04, 6.9581e-05, 0.0),
    6: (-0.44848, -2.12e-02, 3.4993e-03, -1.1536e-03, 1.3536e-03, -6.0121e-04, 5.8356e-05, 0.0),
    7: (24.912, -6.8039e-02, -1.9459e-03, 1.9634e-02, -1.1151e-02, 2.5337e-03, -2.1575e-04, 0.0),
    8: (29.588, -1.2587e-02, 1.3403e-02, -2.1359e-02, 2.8515e-02, -2.203e-02, 7.6117e-03, -9.4089e-04),
    9: (-59.436, 9.4191e-02, 2.5158e-02, -6.9367e-02, 8.921e-02, -6.6405e-02, 2.408e-02, -3.292e-03),
    10: (0.028444, -1.5451e-03, 3.6235e-02, -4.898e-02, 3.5045e-02, -1.3572e-02, 2.5186e-03, -1.6398e-04),
    11: (-53.476, -4.6683e-02, 3.5797e-02, -3.0715e-02, 1.6353e-02, -5.2859e-03, 9.1816e-04, -6.7387e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10545315B2/embodiment-1")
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
