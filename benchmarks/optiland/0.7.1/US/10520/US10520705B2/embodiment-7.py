"""US10520705B2/embodiment-7: miniature camera lens, 6 elements, 4.77 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.77 / 1.85

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.538, None),  # 1: stop
    (1.649, 0.834, (1.545, 56.1)),
    (5.802, 0.1, None),
    (10.265, 0.253, (1.671, 19.3)),
    (3.927, 0.237, None),  # 5
    (INF, 0.091, None),
    (7.599, 0.288, (1.584, 28.2)),
    (6.39, 0.265, None),
    (5.241, 0.3, (1.614, 26)),
    (6.253, 0.468, None),  # 10
    (18.771, 0.605, (1.544, 56)),
    (-1.725, 0.247, None),
    (-3.712, 0.391, (1.534, 55.9)),
    (1.853, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),  # 15
    (INF, 0.528, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.097066, 3.8359e-03, -1.2537e-02, 4.0049e-02, -5.3986e-02, 3.4168e-02, -8.8509e-03, 0.0, 0.0, 0.0),
    3: (10.391, -9.7672e-02, 1.0412e-01, -1.0418e-01, 7.9624e-02, -3.9262e-02, 7.5055e-03, 0.0, 0.0, 0.0),
    4: (66.125, -1.4379e-01, 2.4896e-01, -2.3462e-01, 1.5482e-01, -6.1858e-02, 1.1119e-02, 0.0, 0.0, 0.0),
    5: (11.553, -9.3406e-02, 1.9258e-01, -1.5981e-01, 7.6428e-02, -1.3304e-02, 0.0, 0.0, 0.0, 0.0),
    7: (-89.521, -1.2873e-01, 1.7612e-01, -4.0418e-01, 5.0072e-01, -3.5262e-01, 9.9896e-02, 0.0, 0.0, 0.0),
    8: (22.837, -1.7185e-01, 1.136e-01, -2.0517e-02, -2.7583e-01, 4.2956e-01, -2.8232e-01, 7.0972e-02, 0.0, 0.0),
    9: (-0.13389, -2.006e-01, 1.3464e-01, -9.4951e-02, 3.7167e-02, 2.4787e-03, -1.1779e-02, 3.6543e-03, 0.0, 0.0),
    10: (-8.2386, -1.7146e-01, 8.627e-02, -5.8252e-02, 3.8828e-02, -1.342e-02, 2.0603e-03, -1.081e-04, 0.0, 0.0),
    11: (44.69, 5.5663e-03, -6.3147e-02, 3.916e-02, -2.3742e-02, 1.1079e-02, -2.9451e-03, 4.1914e-04, -2.9195e-05, 7.3271e-07),
    12: (-6.0212, 3.1851e-02, -6.6409e-02, 5.072e-02, -2.3269e-02, 7.4605e-03, -1.6514e-03, 2.3139e-04, -1.7968e-05, 5.8016e-07),
    13: (-4.7218, -1.7073e-01, 8.8736e-02, -1.6378e-02, 1.4527e-04, 4.703e-04, -8.9233e-05, 7.8928e-06, -3.5374e-07, 6.4483e-09),
    14: (-14.05, -1.1956e-01, 7.1795e-02, -2.9487e-02, 8.0423e-03, -1.4814e-03, 1.8004e-04, -1.3591e-05, 5.7114e-07, -1.016e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10520705B2/embodiment-7")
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
