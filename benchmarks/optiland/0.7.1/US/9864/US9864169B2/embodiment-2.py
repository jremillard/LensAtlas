"""US9864169B2/embodiment-2: miniature camera lens, 4 elements, 3.204 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 3.204 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (96.55132457, 0.4, (1.62, 60.32)),  # 1
    (3.786170395, 10.159, None),
    (5.514297637, 1.137, (1.514, 56.55)),
    (-5.622467525, 0.025, None),
    (INF, 2.401, None),  # 5: stop
    (-6.238929767, 0.703, (1.642, 22.46)),
    (4.17933723, 0.288, None),
    (4.480063294, 2.5, (1.544, 56.09)),
    (-3.839895263, 2.636, None),
    (INF, 0.7, (1.517, 64.13)),  # 10
    (INF, 2.051, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.692948, 1.642107e-03, 1.994389e-05, 4.697419e-06, -1.269167e-06),
    4: (-11.68885, -4.817611e-03, 9.298944e-04, -1.14354e-04, 6.167608e-06),
    6: (-6.409486, -1.907146e-02, 1.367434e-03, -1.146448e-04, 1.953134e-06),
    7: (-0.7467641, -2.173473e-02, 1.803852e-03, -1.851475e-04, 7.040105e-06),
    8: (-1.354939, -4.942691e-03, 2.354642e-06, 3.905214e-05, -4.822073e-06),
    9: (-0.5848463, 2.636232e-03, 2.577946e-04, 2.710188e-05, -3.457567e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9864169B2/embodiment-2")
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
