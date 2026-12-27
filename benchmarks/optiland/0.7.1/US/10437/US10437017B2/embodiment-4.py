"""US10437017B2/embodiment-4: miniature camera lens, 5 elements, 4.96 mm, f/2.53. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.96 / 2.53

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.412, None),  # 1: stop
    (1.402, 0.696, (1.544, 56)),
    (24.259, 0.166, None),
    (-10.547, 0.23, (1.639, 23.5)),
    (3.785, 0.319, None),  # 5
    (-10.671, 0.441, (1.66, 20.4)),
    (-7.146, 0.91, None),
    (2.331, 0.358, (1.511, 56.8)),
    (1.622, 0.33, None),
    (10.255, 0.68, (1.634, 23.8)),  # 10
    (6.898, 0.3, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.395, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.28184, 1.5281e-02, 1.2608e-02, 4.6637e-03, 1.8625e-03, 6.0768e-03, 0.0, 0.0),
    3: (-2.7138, -4.5359e-03, 1.1412e-01, -1.6185e-01, 1.6162e-01, -8.8849e-02, 0.0, 0.0),
    4: (-22.479, -1.3529e-02, 3.0782e-01, -4.805e-01, 3.7556e-01, -1.76e-01, 0.0, 0.0),
    5: (-26.188, 1.8576e-02, 4.4199e-01, -1.0423e+00, 2.0149e+00, -2.1965e+00, 1.0058e+00, 0.0),
    6: (-98.717, -1.9449e-01, 2.1488e-01, -2.4302e-01, 5.1504e-01, -4.7873e-01, 1.4812e-01, 0.0),
    7: (-4.1364, -1.3506e-01, 2.1242e-01, -2.9779e-01, 4.2542e-01, -2.7753e-01, 6.6702e-02, 0.0),
    8: (-0.48489, -2.7214e-01, 1.0681e-01, -9.2219e-02, 6.8225e-02, -2.5619e-02, 4.7995e-03, -3.6486e-04),
    9: (-5.9642, -1.194e-01, 1.4339e-02, 4.2527e-03, -4.6502e-03, 2.3102e-03, -5.6383e-04, 5.0744e-05),
    10: (19.749, -8.0011e-02, 3.9405e-02, -1.339e-02, 2.4676e-03, -1.8561e-04, -7.1614e-06, 1.1788e-06),
    11: (-4.2111, -6.7118e-02, 1.6197e-02, 2.7224e-03, -2.8144e-03, 7.1185e-04, -8.1063e-05, 3.5901e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10437017B2/embodiment-4")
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
