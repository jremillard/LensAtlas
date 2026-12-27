"""US10175456B2/embodiment-7: miniature camera lens, 6 elements, 5.26 mm, f/2.48. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.26 / 2.48

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.544, None),  # 1: stop
    (1.317, 0.753, (1.544, 55.9)),
    (17.779, 0.213, None),
    (-3.865, 0.21, (1.66, 20.4)),
    (11.292, 0.162, None),  # 5
    (3.162, 0.24, (1.544, 55.9)),
    (3.172, 0.998, None),
    (-17.566, 0.322, (1.66, 20.4)),
    (-19.156, 0.197, None),
    (-2.887, 0.255, (1.544, 55.9)),  # 10
    (-12.656, 0.169, None),
    (-21.97, 0.582, (1.66, 20.4)),
    (-23.689, 0.3, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.316, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.35754, 1.7909e-02, 1.1305e-02, 1.8989e-02, -2.7339e-02, 2.2489e-02, 0.0, 0.0),
    3: (89.342, 8.1096e-02, 2.4251e-03, -1.4362e-01, 2.6457e-01, -1.4769e-01, 0.0, 0.0),
    4: (-39.776, 3.6733e-01, -5.9482e-01, 8.4888e-01, -5.4981e-01, 1.7131e-02, 0.0, 0.0),
    5: (34.725, 3.6829e-01, -3.6692e-01, 2.7526e-01, 1.3393e+00, -1.5177e+00, 0.0, 0.0),
    6: (-85.339, 8.6368e-02, -4.9638e-01, 1.287e+00, -4.5984e-01, -3.7319e-01, 0.0, 0.0),
    7: (1.053, -1.6038e-01, 3.2278e-01, -4.209e-01, 9.3938e-01, -6.7259e-01, 0.0, 0.0),
    8: (-77.39, -2.6131e-01, 2.6717e-01, -4.1388e-01, 1.5677e-01, 8.1784e-02, -4.4393e-02, 0.0),
    9: (-84.715, -3.568e-01, 4.6818e-01, -5.0231e-01, 2.7115e-01, -6.0668e-02, 3.8197e-03, 0.0),
    10: (-11.024, -2.5814e-01, 2.3451e-01, -4.1439e-02, -4.4305e-02, 2.2604e-02, -2.9916e-03, 0.0),
    11: (-35.923, -3.4436e-02, -3.6711e-02, 5.7025e-02, -3.0305e-02, 6.7709e-03, -5.4507e-04, 0.0),
    12: (65.069, -1.5151e-01, 1.6326e-01, -1.0905e-01, 3.3707e-02, -4.4464e-03, 2.1346e-04, -6.5025e-06),
    13: (-89.463, -1.8318e-01, 1.6295e-01, -8.8687e-02, 2.862e-02, -6.2101e-03, 8.4978e-04, -5.1037e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10175456B2/embodiment-7")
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
