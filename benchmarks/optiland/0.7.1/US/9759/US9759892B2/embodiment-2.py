"""US9759892B2/embodiment-2: wide-angle lens, 5 elements, 3.58 mm, f/2.23. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 3.58 / 2.23

ROWS = [  # radius, thickness, (index, Abbe number)
    (23.172, 0.6, (1.544, 55.9)),  # 1
    (2.237, 1.679, None),
    (-81.211, 3.2, (1.633, 23.4)),
    (-22.777, 0.221, None),
    (-60.848, 0.715, (1.544, 55.9)),  # 5
    (-4.461, -0.261, None),
    (INF, 3.167, None),  # 7: stop
    (4.406, 2.406, (1.67, 55.4)),
    (-4.103, 0.07, None),
    (-4.457, 0.5, (1.847, 23.8)),  # 10
    (131.425, 1.0, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 1.0, None),
    (INF, 0.5, (1.517, 64.2)),
    (INF, 1.903, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-1.0, -2.9871e-03, 5.4557e-04, -3.272e-05, 9.0508e-07, -1.8707e-11),
    2: (-0.080977, -3.9507e-03, -9.1744e-04, 1.8791e-04, -1.5682e-05, 0.0),
    3: (-37.545, -1.9295e-03, -1.9205e-03, 3.9002e-04, -7.7721e-05, 0.0),
    4: (-98.219, 1.9999e-02, -3.1925e-03, -6.7289e-04, 2.7207e-04, 4.3046e-18),
    5: (-98.1, 2.2314e-02, -4.0626e-03, -9.8354e-04, 3.0074e-04, 0.0),
    6: (0.84794, -2.3057e-03, 5.1223e-04, -6.906e-04, 9.4144e-05, 0.0),
    8: (-0.71953, -1.2818e-03, 1.3794e-04, -3.7006e-06, 5.0076e-07, 0.0),
    9: (-0.59365, 1.6116e-03, -1.139e-04, 1.9793e-05, -1.2919e-06, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9759892B2/embodiment-2")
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
