"""US11099359B2/embodiment-7: miniature camera lens, 5 elements, 3.96 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.96 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -4.4041, None),  # 1: stop
    (1.7074, 0.8043, (1.546, 54.11)),
    (14.5065, 0.0783, None),
    (-24.4158, 0.212, (1.666, 20.37)),
    (9.981, 0.3253, None),  # 5
    (INF, 0.4375, (1.666, 20.37)),
    (INF, 0.3507, None),
    (-3.7782, 0.5641, (1.546, 54.11)),
    (-1.6268, 0.0314, None),
    (15.0653, 0.4254, (1.666, 20.37)),  # 10
    (18.6734, 0.2139, None),
    (3.2417, 0.4, (1.546, 54.11)),
    (1.1748, 0.5128, None),
    (INF, 0.21, (1.517, 64.17)),
    (INF, 0.4244, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.8602, 1.1524e-02, 4.5778e-02, -1.3953e-01, 2.6379e-01, -3.2051e-01, 2.3617e-01, -1.006e-01, 1.8276e-02, 0.0),
    3: (-0.6, -9.9043e-02, 8.6264e-02, 6.2608e-02, -3.3817e-01, 4.1562e-01, -2.3677e-01, 6.0085e-02, -4.4813e-03, 0.0),
    4: (-0.6, -1.3223e-01, 3.2222e-01, -2.5678e-01, -3.7032e-02, 2.629e-01, -1.8199e-01, 4.2843e-02, 0.0, 0.0),
    5: (-59.1494, -6.9968e-02, 1.7675e-01, 3.3151e-01, -2.0871e+00, 4.5895e+00, -5.3215e+00, 3.2472e+00, -8.1679e-01, 0.0),
    6: (21.8531, -1.761e-01, 2.3471e-01, -1.0179e+00, 2.3979e+00, -3.2429e+00, 2.3251e+00, -6.8168e-01, 0.0, 0.0),
    7: (-14.7928, -1.0429e-01, 1.2656e-02, 3.1812e-02, -1.656e-01, 2.6452e-01, -1.9069e-01, 6.6756e-02, -9.3551e-03, 0.0),
    8: (0.1078, -4.7581e-02, 3.8399e-02, 2.56e-01, -8.6858e-01, 1.1778e+00, -8.3082e-01, 3.0553e-01, -4.677e-02, 0.0),
    9: (-0.9119, 4.6602e-03, 4.1629e-02, -1.816e-01, 3.23e-01, -3.1492e-01, 1.7446e-01, -4.988e-02, 5.6529e-03, 0.0),
    10: (-6.0, 1.82831e-01, -3.1121e-01, 8.2595e-02, 1.8011e-01, -2.4123e-01, 1.4111e-01, -4.5687e-02, 8.1033e-03, -6.224e-04),
    11: (-6.0, 3.5385e-01, -6.3767e-01, 5.7114e-01, -3.3264e-01, 1.289e-01, -3.2673e-02, 5.1747e-03, -4.6196e-04, 1.7633e-05),
    12: (-1.1565, -1.6365e-01, -6.6414e-02, 1.0645e-01, -4.6768e-02, 1.0152e-02, -1.0735e-03, 2.6572e-05, 4.3899e-06, -2.8636e-07),
    13: (-5.5341, -1.4487e-01, 5.6421e-02, -1.7897e-02, 6.9543e-03, -2.4283e-03, 5.5298e-04, -7.4918e-05, 5.5259e-06, -1.711e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 8, 4: 10, 5: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11099359B2/embodiment-7")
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
