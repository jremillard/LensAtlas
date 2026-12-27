"""US10802251B2/embodiment-1: camera lens, 5 elements, 10.24 mm, f/3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 10.24 / 3

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.418, None),  # 1: stop
    (2.942, 1.062, (1.545, 56)),
    (-7.202, 0.171, None),
    (-3.151, 1.351, (1.614, 26)),
    (10.908, 0.05, None),  # 5
    (2.874, 1.22, (1.671, 19.5)),
    (2.949, 0.38, None),
    (12.992, 0.382, (1.66, 20.4)),
    (-15.23, 0.495, None),
    (-5.055, 0.372, (1.634, 23.8)),  # 10
    (-17.742, 1.5, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 2.814, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.19357, -3.0737e-03, -1.4078e-03, 8.2386e-04, -5.8941e-04, 1.503e-04, -2.1177e-05, 0.0),
    3: (0.43089, 1.8183e-02, -8.2376e-03, 2.5022e-03, -1.4182e-03, 5.2619e-04, -7.342e-05, 0.0),
    4: (-2.3443, 5.6126e-02, -2.578e-02, 8.4219e-03, -2.2988e-03, 5.6562e-04, -6.8904e-05, 0.0),
    5: (25.78, 5.8511e-02, -5.7532e-02, 2.63e-02, -4.9505e-03, -5.3277e-04, 2.2291e-04, 0.0),
    6: (-0.35662, -4.5426e-03, -1.2839e-02, -1.6965e-03, 7.5824e-03, -3.5507e-03, 5.2388e-04, 0.0),
    7: (1.2147, -9.3182e-02, 9.8079e-02, -7.0749e-02, 1.3129e-02, 6.7491e-03, -2.1697e-03, 0.0),
    8: (-3.5593, -8.0541e-02, -1.4709e-02, 3.5955e-01, -5.7337e-01, 3.8815e-01, -1.2253e-01, 1.4786e-02),
    9: (49.137, -4.5564e-02, -5.5895e-02, 4.196e-01, -6.1046e-01, 3.998e-01, -1.2441e-01, 1.4922e-02),
    10: (-27.612, -9.0423e-02, -9.0067e-02, 3.4843e-01, -4.402e-01, 2.7153e-01, -8.2276e-02, 9.7895e-03),
    11: (48.206, -6.3676e-02, 2.2143e-02, 1.8183e-02, -3.6778e-02, 2.299e-02, -6.4695e-03, 6.9134e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10802251B2/embodiment-1")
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
