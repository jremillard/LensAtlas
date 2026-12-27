"""US9791666B2/embodiment-5: miniature camera lens, 4 elements, 4.99 mm, f/2.27. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.99 / 2.27

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.383, 0.86, (1.528, 55.7)),  # 1
    (-11.614, -0.064, None),
    (INF, 0.138, None),  # 3: stop
    (19.151, 0.23, (1.621, 23.5)),
    (2.193, 1.804, None),  # 5
    (-2.443, 0.25, (1.621, 23.5)),
    (-1.48, 0.072, None),
    (-1.183, 0.297, (1.537, 55.9)),
    (-5.54, 0.3, None),
    (INF, 0.3, (1.51, 64.2)),  # 10
    (INF, 0.325, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-3.9677, 1.7705e-01, -1.4818e-01, 2.0438e-01, -2.3004e-01, 1.394e-01, -4.1041e-02),
    2: (-28.163, -3.5031e-02, 2.9858e-01, -6.3033e-01, 5.2057e-01, -1.8652e-01, 1.7669e-02),
    4: (-34.19, 8.798e-02, 1.6431e-01, 7.4241e-02, -1.0771e+00, 1.4644e+00, -5.8924e-01),
    5: (1.0795, 2.2163e-01, -6.7621e-01, 4.1464e+00, -1.0912e+01, 1.3721e+01, -6.3813e+00),
    6: (-12.761, -2.5834e-01, 2.8842e-01, -1.2994e+00, 8.6391e-01, 9.4413e-01, -7.7764e-01),
    7: (-4.4131, 3.5897e-01, -2.3278e-01, -1.754e+00, 2.8685e+00, -1.3865e+00, 1.6032e-01),
    8: (-0.87313, 9.5515e-01, -1.6531e+00, 1.067e+00, 2.4991e-01, -4.8928e-01, 1.3124e-01),
    9: (14.364, 2.0316e-01, -8.2414e-01, 1.3437e+00, -1.1589e+00, 5.1786e-01, -9.1326e-02),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9791666B2/embodiment-5")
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
