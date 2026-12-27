"""US11644651B2/embodiment-1: miniature camera lens, 8 elements, 7.49 mm, f/3.24. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 7.49 / 3.24

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.49, None),  # 1
    (6.37, 1.5, (1.669, 19.5)),
    (-51.502, 0.485, None),
    (263.154, 0.559, (1.582, 30.2)),
    (2.12, 5.432, None),  # 5
    (3.21, 1.05, (1.542, 62.9)),
    (-5.536, -0.132, None),
    (INF, 0.162, None),  # 8: stop
    (-4.267, 0.3, (1.614, 26)),
    (-163.82, 0.182, None),  # 10
    (-500.0, 0.544, (1.529, 58)),
    (-7.171, 1.863, None),
    (6.344, 0.675, (1.701, 14.8)),
    (11.406, 0.17, None),
    (-4.584, 0.3, (1.614, 26)),  # 15
    (30.485, 3.432, None),
    (4.706, 0.691, (1.686, 18.4)),
    (10.204, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 2.077, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (2.865, 3.8184e-03, -5.2209e-04, 9.7466e-05, 3.3665e-05, -1.0003e-05, 9.7957e-07, 0.0),
    3: (-90.0, 1.6754e-02, -9.0875e-03, 4.1213e-03, -8.0999e-04, 4.0344e-05, 8.1343e-06, 0.0),
    4: (45.071, -4.2422e-02, -1.509e-03, 1.0686e-02, -5.3013e-03, 1.1671e-03, -9.9563e-05, 0.0),
    5: (-5.7401, -8.7581e-03, -9.0931e-03, 1.3699e-02, -7.3405e-03, 1.879e-03, -1.9151e-04, 0.0),
    6: (-11.511, 4.1829e-02, -1.8383e-02, 7.7725e-03, -2.892e-03, 6.3204e-04, -7.7254e-05, 0.0),
    7: (0.0, 1.1687e-02, 6.6917e-03, -8.0603e-03, 2.1062e-03, -1.8451e-04, -5.9301e-06, 0.0),
    9: (0.0, 4.2516e-02, -3.064e-03, -3.0546e-03, 7.5238e-04, 0.0, 0.0, 0.0),
    10: (0.0, 2.9888e-02, 6.4669e-03, -9.486e-03, 3.2961e-03, -3.766e-04, 0.0, 0.0),
    11: (0.0, -7.7799e-03, 2.4166e-02, -2.081e-02, 7.3704e-03, -8.6328e-04, 0.0, 0.0),
    12: (0.0, 6.375e-04, 7.952e-03, -6.4587e-03, 2.5038e-03, -2.8103e-04, 0.0, 0.0),
    13: (1.7737, -3.1334e-03, -3.7873e-03, 2.1436e-03, -2.8408e-03, 2.1414e-03, -6.4275e-04, 6.9962e-05),
    14: (0.0, 2.0093e-03, -5.3737e-03, 1.3288e-03, 3.3682e-07, 7.5891e-05, 0.0, 0.0),
    15: (0.0, 1.0791e-01, -3.5285e-02, 1.7403e-02, -7.1486e-03, 1.1386e-03, 0.0, 0.0),
    16: (-90.0, 9.3824e-02, -2.2837e-02, 1.2206e-02, -5.458e-03, 1.3987e-03, -6.4657e-04, 1.6443e-04),
    17: (0.683, -2.0244e-02, 1.3649e-03, -7.8241e-04, 7.7924e-04, -2.9297e-04, 5.2109e-05, -3.9488e-06),
    18: (0.0, -2.1672e-02, 5.5218e-04, 9.7425e-04, -3.0023e-04, 5.1522e-05, -5.1065e-06, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 9, 5: 11, 6: 13, 7: 15, 8: 17}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11644651B2/embodiment-1")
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
