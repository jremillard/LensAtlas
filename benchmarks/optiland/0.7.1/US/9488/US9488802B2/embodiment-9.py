"""US9488802B2/embodiment-9: miniature camera lens, 6 elements, 3.24 mm, f/2.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.24 / 2.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.086, None),  # 1: stop
    (2.33, 0.334, (1.566, 61.1)),
    (7.85, 0.076, None),
    (3.044, 0.282, (1.633, 23.4)),
    (3.315, 0.257, None),  # 5
    (-28.541, 0.629, (1.535, 56.3)),
    (-1.927, 0.185, None),
    (-0.9, 0.336, (1.633, 23.4)),
    (-1.853, 0.05, None),
    (-59.373, 0.916, (1.535, 56.3)),  # 10
    (-0.851, 0.056, None),
    (3.813, 0.464, (1.535, 56.3)),
    (0.699, 0.7, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.411, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-2.6579, 3.7611e-04, 3.5085e-01, -1.1174e+00, 1.1395e+00, 2.0282e+00, -3.6199e+00),
    3: (0.23322, -1.8425e-01, 3.0351e-01, 2.8999e-01, -1.1537e+00, 6.6955e-01, -3.4243e-01),
    4: (-19.999, -3.1653e-01, 5.7514e-01, -1.0964e+00, 1.125e+00, 1.4439e-02, -1.9141e+00),
    5: (-3.1164, -2.8028e-01, 1.4049e-01, -1.6707e-01, 1.1201e-01, -2.7001e-01, 1.111e-01),
    6: (-1.0, -1.1874e-01, -8.73e-02, 1.2137e-01, -1.3086e-01, -1.1287e-01, 1.2615e-01),
    7: (0.28014, -2.5061e-02, -1.9139e-01, 4.9338e-02, 1.2014e-02, -8.9646e-03, 3.4752e-04),
    8: (-1.1162, 2.9924e-01, -9.0597e-01, 1.1222e+00, -9.2228e-01, 6.007e-01, -1.8996e-01),
    9: (-1.187, 1.2198e-01, -2.7603e-01, 3.2651e-01, -2.4657e-01, 1.2932e-01, -2.823e-02),
    10: (-17.665, -1.7204e-01, 1.4571e-01, -1.0227e-01, 1.4052e-02, 3.7322e-03, 2.0052e-03),
    11: (-4.0404, -7.3104e-02, -3.6228e-02, 1.0548e-01, -8.2912e-02, 2.6541e-02, -2.8219e-03),
    12: (-1.0, -1.4166e-01, 3.943e-02, -7.6939e-03, 5.9497e-04, 1.7207e-04, -2.7531e-05),
    13: (-4.2474, -6.9781e-02, 2.2733e-02, -6.0519e-03, 1.0304e-03, -1.0923e-04, 5.5361e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9488802B2/embodiment-9")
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
