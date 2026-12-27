"""US9256054B2/embodiment-9: miniature camera lens, 6 elements, 2.79 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.79 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.693, 0.367, (1.535, 56.3)),  # 1
    (2.894, 0.103, None),
    (INF, -0.068, None),  # 3: stop
    (2.476, 0.258, (1.544, 55.9)),
    (3.352, 0.064, None),  # 5
    (1.425, 0.267, (1.639, 23.5)),
    (1.462, 0.204, None),
    (-3.968, 0.378, (1.53, 55.8)),
    (-1.434, 0.293, None),
    (-1.668, 0.269, (1.614, 25.6)),  # 10
    (-2.154, 0.089, None),
    (1.227, 0.45, (1.535, 55.7)),
    (0.818, 0.4, None),
    (INF, 0.11, (1.517, 64.2)),
    (INF, 0.409, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.84929, -1.0388e-01, 3.2837e-02, -4.5857e-01, 8.3201e-01, -7.5385e-01, 3.197e-01, 0.0),
    2: (-7.2264, -2.6015e-01, -4.6844e-01, 1.4128e+00, 2.1634e-01, -3.7016e+00, 3.2068e+00, 0.0),
    4: (-3.0669, 1.9847e-04, -3.7348e-01, 5.7214e-01, 2.4641e+00, -6.3929e+00, 4.6229e+00, 0.0),
    5: (-29.049, -1.5477e-01, 8.6446e-02, -1.548e+00, 3.4355e+00, -3.4714e+00, 2.6868e+00, 0.0),
    6: (-2.1037, -4.4552e-01, -2.1279e-01, -1.1731e+00, 3.7018e-01, 5.8355e+00, -4.8722e+00, 0.0),
    7: (-1.3655, -1.0692e-01, 5.7768e-02, -3.0521e+00, 1.0008e+01, -1.3385e+01, 6.1135e+00, 0.0),
    8: (7.4059, 6.9639e-02, -4.1058e-02, 1.9032e+00, -3.4299e+00, -1.076e+00, 8.5057e+00, -7.226e+00),
    9: (0.072242, 2.7215e-02, -5.278e-01, 2.5752e+00, -4.9078e+00, 5.5839e+00, -2.409e+00, 0.0),
    10: (-7.9163, 3.4624e-01, -2.3406e+00, 8.4986e+00, -2.2947e+01, 3.8021e+01, -3.3948e+01, 1.218e+01),
    11: (-39.425, -5.6862e-01, 2.1777e+00, -5.7763e+00, 9.0096e+00, -8.0518e+00, 3.7858e+00, -7.2473e-01),
    12: (-18.289, -4.8661e-01, 3.137e-01, -6.8242e-02, -3.4123e-03, 2.5436e-03, 3.8527e-04, 2.2197e-04),
    13: (-5.6714, -2.4421e-01, 1.5715e-01, -6.4721e-02, 1.0999e-02, 2.2042e-04, -1.8541e-04, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9256054B2/embodiment-9")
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
