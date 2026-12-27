"""US8947790B2/embodiment-6: miniature camera lens, 5 elements, 3.49 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.49 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.295, None),  # 1: stop
    (1.462, 0.42, (1.544, 55.9)),
    (2.554, 0.082, None),
    (1.936, 0.254, (1.543, 56.5)),
    (2.127, 0.41, None),  # 5
    (-14.286, 0.411, (1.535, 56.3)),
    (-5.192, 0.45, None),
    (-15.278, 0.449, (1.65, 21.4)),
    (22.835, 0.07, None),
    (1.533, 0.868, (1.514, 56.8)),  # 10
    (1.327, 0.5, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.268, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0016272, -1.7031e-02, 1.0273e-01, -2.1969e-01, 3.1823e-01, -2.1195e-01, 4.5107e-02, 2.0314e-02),
    3: (-21.451, -5.9872e-02, -1.2638e-01, 7.2192e-01, -1.3816e+00, 1.2932e+00, -4.3628e-01, -5.6936e-02),
    4: (-3.7302, -2.6799e-01, -2.8494e-02, 6.664e-01, -1.1377e+00, 1.0077e+00, -3.9086e-01, -4.6945e-02),
    5: (-2.2728, -8.0444e-02, -7.142e-02, 3.0023e-01, -5.1386e-02, -2.2216e-01, 2.2374e-01, -3.798e-02),
    6: (-30.0, -9.4773e-02, -1.531e-01, -2.4352e-01, 2.1183e+00, -5.0178e+00, 5.2532e+00, -1.9518e+00),
    7: (-30.0, -8.215e-02, -1.1057e-01, -5.4047e-01, 1.9159e+00, -2.6657e+00, 1.7428e+00, -4.1188e-01),
    8: (5.0, 3.0409e-01, -5.827e-01, 5.3778e-01, -3.8275e-01, 1.5884e-01, -3.122e-02, 2.2208e-03),
    9: (5.0, 1.2139e-01, -1.6977e-01, 9.189e-02, -3.8529e-02, 1.2161e-02, -2.1565e-03, 1.5115e-04),
    10: (-2.0711, -3.4326e-01, 2.0245e-01, -7.1891e-02, 1.671e-02, -2.4323e-03, 1.9959e-04, -7.0295e-06),
    11: (-3.1575, -1.567e-01, 8.7422e-02, -3.8677e-02, 1.1309e-02, -1.9616e-03, 1.7963e-04, -6.6401e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8947790B2/embodiment-6")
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
