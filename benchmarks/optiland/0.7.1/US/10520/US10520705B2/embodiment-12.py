"""US10520705B2/embodiment-12: miniature camera lens, 6 elements, 4.77 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.77 / 1.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.49, None),  # 1: stop
    (1.783, 0.85, (1.545, 56.1)),
    (-81.301, 0.045, None),
    (-216.282, 0.277, (1.634, 23.8)),
    (4.032, 0.274, None),  # 5
    (INF, 0.197, None),
    (-175.009, 0.308, (1.614, 26)),
    (17.662, 0.14, None),
    (-32.315, 0.266, (1.614, 26)),
    (-31.974, 0.489, None),  # 10
    (3.368, 0.725, (1.544, 56)),
    (46.729, 0.874, None),
    (-72.591, 0.329, (1.534, 55.9)),
    (2.323, 0.4, None),
    (INF, 0.11, (1.517, 64.2)),  # 15
    (INF, 0.218, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.572, -2.2277e-03, 4.5624e-02, -7.9765e-02, 7.3424e-02, -3.5312e-02, 5.8012e-03, 0.0, 0.0, 0.0),
    3: (0.0, -4.2233e-02, 9.923e-02, -1.1118e-01, 5.2867e-02, -1.0092e-02, 0.0, 0.0, 0.0, 0.0),
    4: (-90.0, -3.3186e-02, 1.5863e-01, -1.789e-01, 1.0517e-01, -2.3976e-02, 1.9573e-03, 0.0, 0.0, 0.0),
    5: (2.1946, 5.4964e-03, 8.644e-02, -1.3581e-01, 1.8274e-01, -1.3958e-01, 5.1088e-02, 0.0, 0.0, 0.0),
    7: (-90.0, -1.1552e-01, 1.1191e-01, -2.5728e-01, 2.8357e-01, -1.8982e-01, 5.4721e-02, 0.0, 0.0, 0.0),
    8: (36.719, -1.5781e-01, 1.5262e-01, -1.9066e-01, 1.3822e-01, -7.2168e-02, 1.8776e-02, 0.0, 0.0, 0.0),
    9: (-90.0, -1.7623e-01, 7.0395e-02, 1.1988e-01, -1.7285e-01, 8.5345e-02, -1.5784e-02, 0.0, 0.0, 0.0),
    10: (-90.0, -1.5747e-01, 7.718e-02, 6.3107e-03, -5.4837e-03, -4.5499e-03, 2.4431e-03, -3.2079e-04, 0.0, 0.0),
    11: (-1.0721, -4.9186e-02, -2.1796e-03, 1.4518e-02, -1.1557e-02, 4.3199e-03, -8.8816e-04, 1.0457e-04, -6.6679e-06, 1.7955e-07),
    12: (-90.0, 9.3449e-03, -2.1028e-02, 1.7598e-02, -8.9542e-03, 2.7095e-03, -5.0317e-04, 5.6079e-05, -3.425e-06, 8.7985e-08),
    13: (-75.488, -2.1728e-01, 1.0806e-01, -3.2845e-02, 7.9491e-03, -1.5181e-03, 2.0136e-04, -1.6612e-05, 7.5638e-07, -1.4471e-08),
    14: (-7.7589, -1.2733e-01, 5.1633e-02, -1.3603e-02, 2.2732e-03, -2.281e-04, 1.2559e-05, -3.2407e-07, 4.0663e-09, -1.2304e-10),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10520705B2/embodiment-12")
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
