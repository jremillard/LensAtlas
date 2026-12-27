"""US10031318B2/embodiment-2: miniature camera lens, 6 elements, 5.11 mm, f/2.15. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.11 / 2.15

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.35, None),  # 1: stop
    (2.153, 0.584, (1.544, 55.9)),
    (13.454, 0.133, None),
    (15.63, 0.257, (1.66, 20.4)),
    (5.247, 0.223, None),  # 5
    (INF, 0.15, None),
    (INF, 0.832, (1.544, 55.9)),
    (-8.564, 0.142, None),
    (-16.608, 0.482, (1.639, 23.5)),
    (63.912, 0.432, None),  # 10
    (3.111, 0.699, (1.544, 55.9)),
    (9.214, 0.611, None),
    (5.64, 0.551, (1.515, 56.5)),
    (1.67, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),  # 15
    (INF, 0.421, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.34257, -4.585e-03, 6.599e-03, -1.4134e-02, 1.111e-02, -3.41e-03, -4.8699e-04, 0.0),
    3: (77.964, -2.7479e-02, 1.6212e-02, -3.8659e-03, -8.6678e-03, 8.3662e-03, -3.2869e-03, 0.0),
    4: (-90.0, -5.6441e-02, 5.4052e-02, -1.2757e-02, -1.5194e-02, 1.8821e-02, -5.931e-03, 0.0),
    5: (-89.35, 2.5843e-02, -6.4085e-02, 1.222e-01, -1.1832e-01, 6.1407e-02, -1.0926e-02, 0.0),
    7: (0.0, -5.2754e-02, -5.8743e-05, -3.4193e-02, 4.1863e-02, -3.0101e-02, 1.0311e-02, 0.0),
    8: (25.378, -1.0071e-01, 4.7918e-02, -2.1664e-02, -5.2037e-03, 8.9216e-03, -3.0744e-03, 3.1345e-04),
    9: (13.778, -1.3965e-01, 1.0816e-01, -4.2285e-02, 1.2599e-03, 4.6132e-03, -1.2904e-03, 0.0),
    10: (-1.4264, -1.1914e-01, 7.4346e-02, -2.2474e-02, 1.7221e-03, 1.4359e-03, -6.3155e-04, 8.9175e-05),
    11: (-14.471, 2.2192e-02, -4.6873e-02, 2.9017e-02, -1.5631e-02, 5.4362e-03, -1.0725e-03, 8.9285e-05),
    12: (-73.793, 6.5315e-02, -3.6874e-02, 9.6453e-03, -1.4718e-03, 1.3059e-04, -5.8567e-06, 8.1105e-08),
    13: (-1.6851, -1.3605e-01, 4.9379e-02, -1.0334e-02, 1.4732e-03, -1.4382e-04, 8.6589e-06, -2.4157e-07),
    14: (-5.5848, -6.5013e-02, 2.1144e-02, -5.0958e-03, 8.0564e-04, -8.2387e-05, 4.9024e-06, -1.2637e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10031318B2/embodiment-2")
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
