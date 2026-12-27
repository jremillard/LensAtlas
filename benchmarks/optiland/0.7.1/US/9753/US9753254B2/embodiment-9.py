"""US9753254B2/embodiment-9: miniature camera lens, 4 elements, 6.86 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.86 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.495, None),  # 1: stop
    (1.817, 0.636, (1.535, 55.7)),
    (11.899, 0.197, None),
    (-1.85, 0.25, (1.64, 23.3)),
    (-3.767, 1.398, None),  # 5
    (13.581, 0.928, (1.535, 55.7)),
    (-2.597, 0.702, None),
    (-13.13, 0.25, (1.535, 55.7)),
    (2.066, 1.0, None),
    (INF, 0.5, (1.517, 64.2)),  # 10
    (INF, 1.25, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-1.1445, 3.4257e-02, 3.9829e-03, -2.3829e-04, 6.5293e-04, 4.8127e-04, 0.0),
    3: (88.889, 6.4341e-02, -1.971e-02, -1.0935e-03, 1.3661e-03, -2.3479e-03, 0.0),
    4: (-3.7046, 3.6507e-01, -3.581e-01, 2.733e-01, -1.3129e-01, 2.7048e-02, 0.0),
    5: (-4.6943, 3.5967e-01, -2.6614e-01, 1.7221e-01, -4.6855e-02, -1.2068e-02, 1.1066e-02),
    6: (60.996, 3.2129e-02, -3.1074e-02, 1.147e-02, -5.3691e-03, 1.5994e-03, -1.6732e-04),
    7: (-10.292, -3.6148e-02, -1.8569e-03, -5.8362e-03, 3.14e-03, -4.6275e-04, -2.3006e-06),
    8: (80.887, -1.7238e-01, 3.6846e-02, 3.7379e-03, -1.778e-03, 7.3595e-04, 7.8475e-06),
    9: (-8.301, -9.5638e-02, 4.0776e-02, -1.5789e-03, -2.6279e-03, 3.0328e-04, 9.36e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9753254B2/embodiment-9")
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
