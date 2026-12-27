"""US11567299B2/embodiment-2: miniature camera lens, 7 elements, 6.154 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.154 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.334, None),  # 1: stop
    (6.450400783, 0.47, (2.001, 29.13)),
    (-62.83852368, 0.05, None),
    (-300.1979324, 0.2, (1.583, 30.2)),
    (4.562688048, 0.583, None),  # 5
    (21.7287835, 1.636, (1.565, 58)),
    (-5.917507151, 0.05, None),
    (-19.78096616, 0.799, (1.661, 20.4)),
    (257.5088701, 0.967, None),
    (-2.918494618, 1.351, (1.565, 58)),  # 10
    (-1.84078898, 0.05, None),
    (-3.046498613, 0.694, (1.565, 54.5)),
    (-3.136061902, 0.05, None),
    (3.413448149, 1.055, (1.661, 20.4)),
    (1.905237308, 1.4, None),  # 15
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.916, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.008592067, -1.804998e-03, 7.720162e-04, -2.72638e-04, 1.950868e-05),
    3: (-50.0, 1.315829e-02, -3.415541e-03, 3.881414e-04, -1.361557e-05),
    4: (-50.0, 1.725199e-02, -6.925912e-03, 1.319779e-03, -8.588894e-05),
    5: (-2.621055, -5.775971e-03, 4.727184e-06, 1.256034e-04, -2.250497e-05),
    6: (-0.410225, -1.572264e-03, -3.560335e-04, -1.989598e-05, -1.431487e-05),
    7: (0.5682361, -8.810532e-03, 5.998256e-04, -8.776895e-05, 1.224441e-06),
    8: (16.56907, -1.084299e-02, -3.954749e-05, -6.774485e-05, 1.028965e-05),
    9: (-50.0, -1.958976e-03, -6.72822e-04, 6.518929e-05, -6.32408e-07),
    10: (-3.037213, -8.201802e-03, 4.852005e-04, 7.751649e-05, -4.188113e-06),
    11: (-3.071622, -5.682403e-03, 2.310304e-04, 1.594305e-06, 3.553474e-07),
    12: (-6.686955, 3.702756e-03, -1.138177e-04, -8.65184e-06, 3.04567e-07),
    13: (-2.126259, 4.95329e-04, 1.796575e-04, -3.947078e-06, -9.55959e-08),
    14: (-5.568998, -3.260494e-03, -6.174505e-05, 6.604382e-06, -1.448456e-07),
    15: (-3.771665, -3.329339e-03, 9.267181e-05, -1.601549e-06, 6.192544e-09),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11567299B2/embodiment-2")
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
