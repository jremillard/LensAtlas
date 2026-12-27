"""US10302916B2/embodiment-4: miniature camera lens, 4 elements, 3.3 mm, f/1.33. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.3 / 1.33

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.221, None),  # 1: stop
    (2.462, 0.624, (1.619, 23.5)),
    (7.283, 0.573, None),
    (4.027, 0.26, (1.536, 55.9)),
    (5.278, 0.644, None),  # 5
    (-0.986, 0.499, (1.619, 23.5)),
    (-1.16, 0.035, None),
    (1.332, 0.693, (1.619, 23.5)),
    (1.538, 1.0, None),
    (INF, 0.3, (1.51, 64.2)),  # 10
    (INF, 0.354, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-14.572, 9.9567e-02, -8.32e-02, 3.0375e-02, -1.837e-03, -4.2558e-03, 0.0, 0.0),
    3: (4.9986, -4.2857e-02, -3.9066e-03, -1.6391e-02, 7.002e-03, -1.6961e-03, 0.0, 0.0),
    4: (5.1165, 6.4672e-02, -3.8797e-01, 4.1651e-01, -3.5606e-01, 1.6384e-01, -2.7783e-02, 0.0),
    5: (-85.195, 2.0985e-01, -4.175e-01, 3.3986e-01, -1.6065e-01, 1.8274e-02, 1.2137e-02, -3.105e-03),
    6: (-0.8334, 3.5827e-01, -4.2228e-01, 3.3834e-01, -1.396e-01, 2.7994e-02, -7.8697e-04, -4.508e-04),
    7: (-0.5568, 9.0846e-02, -1.4198e-01, 2.7249e-01, -3.0204e-01, 1.8522e-01, -5.3587e-02, 5.8363e-03),
    8: (-4.0299, -4.3345e-02, 3.4246e-02, -2.3955e-02, 9.1354e-03, -1.8252e-03, 1.6679e-04, -4.4947e-06),
    9: (-0.58804, -1.748e-01, 9.365e-02, -5.1721e-02, 1.8143e-02, -3.8451e-03, 4.445e-04, -2.1968e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10302916B2/embodiment-4")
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
