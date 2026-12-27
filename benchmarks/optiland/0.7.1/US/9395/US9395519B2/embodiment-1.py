"""US9395519B2/embodiment-1: miniature camera lens, 6 elements, 4.81 mm, f/2.22. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.81 / 2.22

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.196, 0.397, (1.544, 55.9)),  # 1
    (2.778, 0.088, None),
    (INF, 0.018, None),  # 3: stop
    (2.376, 0.509, (1.544, 55.9)),
    (-11.441, 0.051, None),  # 5
    (25.261, 0.3, (1.844, 24.8)),
    (3.461, 0.499, None),
    (-23.083, 0.43, (1.634, 23.8)),
    (-114.78, 0.589, None),
    (4.879, 0.952, (1.544, 55.9)),  # 10
    (-1.529, 0.225, None),
    (-4.003, 0.451, (1.535, 55.7)),
    (1.336, 0.75, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.401, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.4832, -2.5293e-02, 4.0536e-03, -1.6158e-02, 4.016e-03, 1.6293e-06, -3.3851e-10, -2.8676e-11),
    2: (-7.7152, -1.117e-01, 1.6113e-02, 1.5387e-02, 6.214e-04, -3.0737e-03, 1.1045e-10, 7.7362e-12),
    4: (-10.903, -4.5821e-02, -1.0036e-01, 1.4642e-01, -5.4444e-02, 6.0031e-04, 7.8686e-11, 6.0603e-12),
    5: (-87.367, -9.7909e-02, 1.2639e-01, -1.1837e-01, 4.5895e-02, -7.6088e-03, -1.5643e-10, -1.2089e-11),
    6: (-90.0, -4.7122e-02, 1.8346e-01, -2.2669e-01, 1.0651e-01, -1.2956e-02, -8.8952e-04, 1.601e-11),
    7: (5.6179, -3.3087e-02, 1.0157e-01, -1.5632e-01, 1.0332e-01, -3.511e-02, 5.8677e-03, -1.4141e-11),
    8: (-88.459, -1.2196e-01, 6.1199e-02, -3.2032e-02, 2.0845e-02, -3.8188e-03, -1.1808e-03, -3.0852e-10),
    9: (90.0, -1.3205e-01, 6.3427e-02, -4.0686e-02, 2.29e-02, -4.4894e-03, 1.3575e-04, -3.6945e-05),
    10: (2.1494, -2.0598e-02, 1.9422e-02, -1.2558e-02, 2.107e-03, 1.2014e-04, -6.4315e-05, 4.7448e-06),
    11: (-9.6844, -1.5606e-02, 1.0035e-01, -6.3732e-02, 1.8924e-02, -3.004e-03, 2.4339e-04, -7.8738e-06),
    12: (0.25786, -8.9382e-03, 3.5669e-02, -2.2725e-02, 7.6103e-03, -1.3438e-03, 1.1709e-04, -3.9683e-06),
    13: (-8.2314, -3.1051e-02, 9.7672e-03, -2.8101e-03, 4.5937e-04, -3.8165e-05, 1.3882e-06, -1.3122e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9395519B2/embodiment-1")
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
