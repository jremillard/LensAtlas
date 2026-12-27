"""US10895718B2/embodiment-5: wide-angle lens, 7 elements, 4.34 mm, f/1.83. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 4.34 / 1.83

ROWS = [  # radius, thickness, (index, Abbe number)
    (-3.364, 0.273, (1.545, 56.1)),  # 1
    (-4.455, 0.311, None),
    (INF, -0.299, None),
    (2.037, 0.549, (1.544, 56)),
    (4.08, 0.129, None),  # 5
    (INF, 0.396, None),  # 6: stop
    (-91.743, 0.684, (1.542, 62.9)),
    (-2.83, -0.366, None),
    (INF, 0.4, None),
    (137.6, 0.347, (1.66, 20.4)),  # 10
    (8.175, 0.651, None),
    (-4.084, 0.346, (1.671, 19.5)),
    (-7.625, 0.117, None),
    (-3.721, 0.982, (1.544, 56)),
    (-0.976, 0.129, None),  # 15
    (7.682, 0.605, (1.534, 55.9)),
    (0.985, 0.956, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.395, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-22.181, 4.9506e-02, -2.0972e-02, 1.3898e-02, -5.3107e-03, 1.1123e-03, -9.4898e-05, 0.0, 0.0, 0.0),
    2: (-27.572, 6.7025e-02, -2.7096e-02, 2.1264e-02, -7.8137e-03, 1.425e-03, -1.0866e-05, 0.0, 0.0, 0.0),
    4: (0.32244, -5.085e-02, 3.9042e-02, -4.9801e-02, 3.9014e-02, -1.8043e-02, 3.073e-03, 0.0, 0.0, 0.0),
    5: (-13.204, -2.1461e-02, 1.8188e-02, -2.1858e-02, 1.0991e-02, -5.279e-03, 1.4608e-03, 0.0, 0.0, 0.0),
    7: (2.2916, -1.8797e-02, -2.917e-03, -1.6562e-02, 1.4476e-02, -1.0563e-02, 2.3927e-03, 0.0, 0.0, 0.0),
    8: (-29.471, -2.0409e-01, 2.292e-01, -2.4742e-01, 1.6357e-01, -6.6793e-02, 1.5451e-02, -1.7122e-03, 0.0, 0.0),
    10: (90.0, -8.9552e-02, 4.525e-02, -4.1951e-02, 9.4713e-03, 2.1084e-03, -4.3429e-04, -2.4362e-04, 0.0, 0.0),
    11: (-37.469, -4.654e-02, 2.3193e-03, 1.7585e-03, -9.5028e-03, 6.2472e-03, -1.9703e-03, 2.8579e-04, 0.0, 0.0),
    12: (3.5947, -3.6516e-02, -1.7877e-02, -1.7177e-02, 3.1764e-02, -2.2326e-02, 8.4933e-03, -1.489e-03, 8.584e-05, 0.0),
    13: (-10.72, -4.7958e-02, -3.2483e-03, -1.0495e-02, 1.37e-02, -7.2622e-03, 2.0596e-03, -2.6837e-04, 8.0797e-06, 6.5391e-07),
    14: (-0.37982, -5.3152e-02, 3.2248e-02, -2.8858e-02, 2.6589e-02, -1.3431e-02, 3.7145e-03, -5.6844e-04, 4.5173e-05, -1.4531e-06),
    15: (-3.8173, -1.2735e-01, 9.0447e-02, -5.9551e-02, 2.8707e-02, -8.1181e-03, 1.3375e-03, -1.273e-04, 6.4936e-06, -1.3732e-07),
    16: (-10.076, -4.3601e-02, 1.1933e-02, -3.1686e-03, 6.4625e-04, -8.4042e-05, 6.7453e-06, -3.2524e-07, 8.6602e-09, -9.8057e-11),
    17: (-4.9746, -2.6458e-02, 6.8949e-03, -1.4926e-03, 2.3146e-04, -2.4949e-05, 1.7863e-06, -7.9936e-08, 2.0067e-09, -2.1442e-11),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 7, 4: 10, 5: 12, 6: 14, 7: 16}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10895718B2/embodiment-5")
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
