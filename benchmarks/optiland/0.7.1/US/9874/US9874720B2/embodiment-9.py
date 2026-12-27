"""US9874720B2/embodiment-9: miniature camera lens, 5 elements, 4.04 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.04 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.327, None),  # 1: stop
    (1.452, 0.515, (1.535, 55.7)),
    (11.605, 0.054, None),
    (9.56, 0.24, (1.639, 23.5)),
    (2.391, 0.339, None),  # 5
    (7.86, 0.26, (1.607, 26.6)),
    (8.97, 0.424, None),
    (2.422, 0.332, (1.583, 30.2)),
    (2.454, 0.555, None),
    (1.567, 0.762, (1.514, 56.8)),  # 10
    (1.421, 0.4, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.601, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-3.1911, 1.2148e-01, 3.8839e-02, -1.9616e-01, 2.956e-01, -1.5274e-01, 2.4472e-03, -3.0268e-03),
    3: (90.0, -1.9127e-01, 4.0471e-01, -3.3644e-01, 6.0338e-02, 1.4423e-02, 7.4058e-03, -1.6242e-02),
    4: (15.426, -2.6066e-01, 7.0067e-01, -7.804e-01, 5.3976e-01, -5.0192e-01, 4.3887e-01, -1.531e-01),
    5: (-14.164, -1.4643e-03, 4.6136e-01, -1.2949e+00, 3.325e+00, -5.6068e+00, 5.0607e+00, -1.8012e+00),
    6: (22.746, -2.6357e-01, 4.6096e-01, -1.792e+00, 4.6139e+00, -6.8958e+00, 5.5061e+00, -1.7519e+00),
    7: (-89.68, -2.7532e-01, 5.2607e-01, -1.5836e+00, 2.9676e+00, -3.2121e+00, 1.8714e+00, -4.2724e-01),
    8: (-56.522, 7.6743e-02, -1.6757e-01, 1.6565e-01, -1.6726e-01, 9.989e-02, -3.0189e-02, 3.7226e-03),
    9: (-56.903, -4.5528e-02, 1.1855e-01, -1.5783e-01, 9.385e-02, -2.9134e-02, 4.6521e-03, -3.1116e-04),
    10: (-9.317, -9.195e-02, 3.8924e-03, 1.1789e-02, -4.2375e-03, 6.8265e-04, -5.5525e-05, 1.8696e-06),
    11: (-5.4248, -5.9617e-02, 1.3412e-02, -3.2822e-03, 5.2692e-04, -4.2249e-05, 7.1991e-07, 8.4716e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9874720B2/embodiment-9")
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
