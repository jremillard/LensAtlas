"""US12117596B2/embodiment-1: wide-angle lens, 5 elements, 2.82 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.82 / 2.05

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.059, None),  # 1: stop
    (1.806, 0.619, (1.534, 55.9)),
    (-100.0, 0.068, None),
    (INF, 0.173, None),
    (-22.596, 0.223, (1.66, 20.4)),  # 5
    (7.081, 0.238, None),
    (11.296, 0.302, (1.566, 37.4)),
    (2.34, 0.12, None),
    (2.5, 0.671, (1.544, 56)),
    (-0.827, 0.072, None),  # 10
    (3.227, 0.359, (1.544, 56)),
    (0.603, 0.6, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.315, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A26
    2: (-10.361, 1.7707e-01, -2.8512e-01, 1.0014e-01, 1.62e-01, -4.5583e-01, 1.0547e-01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (0.0, -2.0012e-01, -6.8079e-02, -4.5967e-02, -2.8868e-01, 9.9832e-01, -6.7336e-01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (0.0, -3.4667e-01, 3.8213e-01, -1.3748e+00, 3.2226e+00, -2.7806e+00, 8.8231e-01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (54.13, -1.8027e-01, 5.0746e-02, 3.4867e-01, -4.9494e-01, 4.4835e-01, -2.0728e-01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (0.0, -2.8097e-01, 5.2526e-01, -1.9881e+00, 5.0831e+00, -7.6895e+00, 6.8599e+00, -3.2964e+00, 6.5174e-01, 0.0, 0.0, 0.0, 0.0),
    8: (-6.439, -6.059e-01, 1.6276e+00, -3.9229e+00, 5.0937e+00, -3.2019e+00, -2.198e-02, 1.4211e+00, -8.2428e-01, 1.5114e-01, 0.0, 0.0, 0.0),
    9: (-0.1584, -4.3576e-01, 1.5654e+00, -3.4379e+00, 5.0666e+00, -5.3052e+00, 3.9344e+00, -2.0431e+00, 7.2669e-01, -1.6864e-01, 2.2969e-02, -1.3894e-03, -5.3223e-07),
    10: (-1.0, 5.6569e-01, -1.1077e+00, 2.5493e+00, -3.338e+00, 2.5763e+00, -1.2446e+00, 3.8303e-01, -7.3157e-02, 7.9162e-03, -3.7108e-04, 1.833e-05, 0.0),
    11: (-0.0041143, -6.2411e-01, 9.1018e-01, -1.0986e+00, 8.3225e-01, -3.469e-01, 5.9414e-02, 1.1054e-02, -8.3965e-03, 2.0455e-03, -2.6531e-04, 0.0, 0.0),
    12: (-3.6578, -3.586e-01, 5.7269e-01, -7.2151e-01, 6.456e-01, -4.0628e-01, 1.8037e-01, -5.6477e-02, 1.2357e-02, -1.8443e-03, 1.7864e-04, -1.0108e-05, 2.5332e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12117596B2/embodiment-1")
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
