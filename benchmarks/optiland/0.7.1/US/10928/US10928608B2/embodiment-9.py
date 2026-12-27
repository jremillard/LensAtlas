"""US10928608B2/embodiment-9: wide-angle lens, 6 elements, 3.65 mm, f/1.99. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.65 / 1.99

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.285, 0.461, (1.545, 56.1)),  # 1
    (4.971, 0.123, None),
    (INF, 0.248, None),  # 3: stop
    (-7.949, 0.509, (1.544, 56)),
    (-2.021, -0.225, None),  # 5
    (INF, 0.235, None),
    (6.319, 0.22, (1.669, 19.4)),
    (2.863, 0.423, None),
    (-5.141, 0.482, (1.582, 30.2)),
    (-157.758, 0.221, None),  # 10
    (-4.838, 1.228, (1.544, 56)),
    (-0.859, 0.01, None),
    (2.927, 0.628, (1.566, 37.4)),
    (0.757, 1.1, None),
    (INF, 0.11, (1.517, 64.2)),  # 15
    (INF, 0.179, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-1.5348, 1.0154e-02, 1.1132e-02, -3.4959e-02, 3.7266e-02, -2.7484e-02, 7.6078e-03, 0.0, 0.0, 0.0),
    2: (7.7167, -1.5032e-02, -3.3091e-02, 4.8523e-02, -9.313e-02, 7.49e-02, -2.0261e-02, 0.0, 0.0, 0.0),
    4: (-46.383, -5.5712e-02, -1.9457e-02, -6.093e-02, 1.2509e-01, -1.6231e-01, 6.5543e-02, 0.0, 0.0, 0.0),
    5: (-0.50808, 1.435e-02, -1.4824e-01, 1.8823e-01, -2.0874e-01, 1.2376e-01, -3.6531e-02, 0.0, 0.0, 0.0),
    7: (12.65, -1.2573e-01, 3.9944e-02, -7.6738e-02, 4.8425e-02, -1.9513e-02, -1.1122e-03, -9.2495e-04, 0.0, 0.0),
    8: (-29.215, -7.9823e-03, -3.8542e-02, 2.4736e-02, -9.9259e-03, 8.6225e-05, 2.4774e-03, -8.2243e-04, 0.0, 0.0),
    9: (-36.858, -9.8168e-02, -2.5881e-03, 6.7582e-02, -1.1588e-01, 9.283e-02, -3.1919e-02, 3.7674e-03, 0.0, 0.0),
    10: (-90.0, -6.9336e-02, 2.1244e-02, -6.8954e-03, 4.0608e-03, -4.9298e-03, 1.1691e-03, 2.4929e-06, 0.0, 0.0),
    11: (4.8795, -2.2253e-02, -3.9756e-02, 1.1151e-01, -1.3737e-01, 1.1232e-01, -6.0431e-02, 1.9294e-02, -3.2403e-03, 2.1945e-04),
    12: (-3.4645, -1.0073e-01, 1.5257e-02, 3.099e-02, -3.8584e-02, 2.2344e-02, -7.2684e-03, 1.3805e-03, -1.4406e-04, 6.3819e-06),
    13: (-1.0857, -8.542e-02, 4.0371e-02, -1.4982e-02, 3.6205e-03, -5.5986e-04, 5.5336e-05, -3.3886e-06, 1.1727e-07, -1.7549e-09),
    14: (-4.2244, -2.3909e-02, 8.155e-03, -2.1263e-03, 3.5184e-04, -3.7319e-05, 2.5614e-06, -1.1189e-07, 2.8748e-09, -3.3422e-11),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10928608B2/embodiment-9")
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
