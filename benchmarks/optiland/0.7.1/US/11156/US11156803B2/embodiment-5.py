"""US11156803B2/embodiment-5: miniature camera lens, 6 elements, 3.21 mm, f/1.81. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 450.0
STOP = 1
EPD = 3.21 / 1.81

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.37, None),  # 1: stop
    (1.21, 0.591, (1.522, 62.2)),
    (4.852, 0.052, None),
    (7.352, 0.16, (1.68, 18.4)),
    (3.538, 0.178, None),  # 5
    (INF, 0.105, None),
    (15.882, 0.282, (1.544, 56)),
    (12.406, 0.19, None),
    (7.437, 0.262, (1.582, 30.2)),
    (3.149, 0.209, None),  # 10
    (1.689, 0.537, (1.544, 56)),
    (-13.518, 0.581, None),
    (-0.89, 0.253, (1.534, 55.9)),
    (-4.125, 0.15, None),
    (INF, 0.145, (1.517, 64.2)),  # 15
    (INF, 0.106, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.36743, -2.6641e-02, -3.7622e-02, 1.6645e-01, -6.6859e-01, 9.6443e-01, -6.1768e-01, 0.0, 0.0, 0.0),
    3: (2.8652, -1.9845e-01, 3.8312e-01, -6.5523e-01, 8.5916e-01, -8.2247e-01, 2.9261e-01, 0.0, 0.0, 0.0),
    4: (36.529, -2.3995e-01, 7.4117e-01, -9.4818e-01, 7.906e-01, -1.9369e-01, 0.0, 0.0, 0.0, 0.0),
    5: (-26.14, -3.1706e-03, 6.2919e-01, -1.6352e+00, 4.6882e+00, -7.7231e+00, 5.9342e+00, 0.0, 0.0, 0.0),
    7: (10.0, -2.3923e-01, 3.2386e-01, -2.26e+00, 6.645e+00, -1.0476e+01, 6.7213e+00, 0.0, 0.0, 0.0),
    8: (-63.988, -2.4515e-01, 1.0115e-01, 7.2136e-01, -6.3845e+00, 1.8717e+01, -2.7994e+01, 2.1394e+01, -6.4565e+00, 0.0),
    9: (-50.0, -5.8385e-01, 1.5893e+00, -3.6157e+00, 5.0812e+00, -4.3102e+00, 2.0699e+00, -4.3637e-01, 0.0, 0.0),
    10: (-8.0655, -8.6305e-01, 1.8951e+00, -3.2937e+00, 3.864e+00, -2.7663e+00, 1.1623e+00, -2.6507e-01, 2.541e-02, 0.0),
    11: (-7.9731, -2.6879e-01, 3.5624e-01, -4.5337e-01, 4.1357e-01, -2.9435e-01, 1.4968e-01, -4.7181e-02, 8.0578e-03, -5.6766e-04),
    12: (0.0, 9.5753e-03, -1.6415e-01, 3.4433e-01, -3.4224e-01, 1.9455e-01, -6.7584e-02, 1.4228e-02, -1.6752e-03, 8.5169e-05),
    13: (-3.2263, -2.0718e-01, 1.0945e-01, 1.1282e-01, -1.3802e-01, 6.3198e-02, -1.5695e-02, 2.2355e-03, -1.7228e-04, 5.5837e-06),
    14: (-88.935, -6.9429e-02, 5.9523e-02, -3.5249e-02, 1.5123e-02, -5.6985e-03, 1.5464e-03, -2.5032e-04, 2.1443e-05, -7.529e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11156803B2/embodiment-5")
    lens.surfaces.add(index=0, thickness=distance)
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


lens = build(ROWS, EPD, distance=OBJECT_DISTANCE)
out = {"f": value(lens.paraxial.f2())}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
