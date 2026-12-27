"""US9335514B2/embodiment-5: miniature camera lens, 5 elements, 1.29 mm, f/1.63. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 1.29 / 1.63

ROWS = [  # radius, thickness, (index, Abbe number)
    (6.644, 0.476, (1.639, 23.5)),  # 1
    (8.5, 0.312, None),
    (INF, 0.012, None),  # 3: stop
    (-74.1, 0.42, (1.544, 55.9)),
    (-1.476, 0.03, None),  # 5
    (-100.0, 0.23, (1.639, 23.5)),
    (2.425, 0.05, None),
    (-3.504, 0.588, (1.544, 55.9)),
    (-0.503, 0.03, None),
    (0.739, 0.28, (1.544, 55.9)),  # 10
    (0.382, 0.375, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.19, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-29.497, 2.7833e-01, -5.4856e-02, -8.9979e-02, 5.1953e-01, -6.2954e-01, 3.4389e-01, 0.0),
    2: (-51.09, 6.9815e-01, -9.9028e-02, 3.9494e-01, -1.0902e+01, 6.9141e+01, -9.6443e+01, 0.0),
    4: (-57.05, 4.5017e-02, 1.1354e+00, -4.8471e+01, 3.5124e+02, -1.1173e+03, 0.0, 0.0),
    5: (-1.6163, -3.6716e+00, 2.7424e+01, -1.7338e+02, 5.4649e+02, -6.7304e+02, 0.0, 0.0),
    6: (21.746, -4.6552e+00, 2.5805e+01, -1.6483e+02, 5.4611e+02, -6.2592e+02, 0.0, 0.0),
    7: (4.5447, -3.4134e-01, -3.6993e+00, 8.2475e+00, -6.3547e+00, 0.0, 0.0, 0.0),
    8: (9.0683, 1.963e+00, -8.7816e+00, 1.1679e+01, 3.9415e+01, -1.6757e+02, 2.3775e+02, -1.2591e+02),
    9: (-4.8148, -2.4201e+00, 1.2607e+01, -4.7144e+01, 1.0854e+02, -1.23e+02, 5.3508e+01, 0.0),
    10: (-5.338, -5.8775e-01, 7.4575e-01, -2.4906e+00, 6.4376e+00, -9.0807e+00, 6.6249e+00, -1.9314e+00),
    11: (-3.2167, -6.2816e-01, 1.1652e+00, -2.235e+00, 3.1513e+00, -2.7699e+00, 1.3188e+00, -2.5778e-01),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9335514B2/embodiment-5")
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
