"""US10698180B2/embodiment-5: wide-angle lens, 7 elements, 1.19 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 1.19 / 1.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (12.584, 1.25, (1.569, 56.1)),  # 1
    (4.979, 2.653, None),
    (22.65, 0.756, (1.544, 55.9)),
    (2.024, 2.608, None),
    (-4.201, 2.738, (1.639, 23.5)),  # 5
    (-4.406, 2.834, None),
    (INF, -0.156, None),  # 7: stop
    (5.5, 1.205, (1.582, 30.2)),
    (-6.96, 0.521, None),
    (INF, 0.199, None),  # 10
    (7.796, 1.082, (1.639, 23.5)),
    (0.811, 0.03, (1.485, 53.2)),
    (0.719, 3.38, (1.544, 55.9)),
    (-2.446, 0.8, None),
    (INF, 0.3, (1.517, 64.2)),  # 15
    (INF, 0.2, None),
    (INF, 0.4, (1.517, 64.2)),
    (INF, 0.565, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-9.2975, 1.1185e-03, -8.3316e-05, 5.1278e-06, -7.4638e-08, 0.0),
    4: (-0.48668, -1.4537e-02, 3.4209e-04, -1.301e-04, 1.4429e-06, 0.0),
    5: (-1.0277, -8.1613e-03, 1.2928e-03, 1.5167e-05, -9.288e-06, 0.0),
    6: (-3.5576, -6.9563e-04, 4.9224e-04, 3.895e-05, -9.1898e-06, 0.0),
    8: (5.6129, 1.7466e-02, -8.2354e-04, 1.599e-03, -2.0754e-04, 0.0),
    9: (-22.066, 2.3588e-02, 1.2991e-03, 1.6374e-03, 4.8659e-04, 0.0),
    11: (17.23, -7.6045e-03, -1.0148e-03, 5.1728e-04, -1.436e-04, 0.0),
    12: (-1.1367, -1.7334e-01, 1.3702e-01, -5.5361e-02, 1.0652e-02, -7.7598e-04),
    13: (-0.87358, -4.6296e-01, 3.4322e-01, -1.4988e-01, 3.0871e-02, -2.6199e-03),
    14: (-1.5856, 1.2594e-02, -1.838e-03, 1.269e-04, -5.2033e-06, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 11, 7: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10698180B2/embodiment-5")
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
