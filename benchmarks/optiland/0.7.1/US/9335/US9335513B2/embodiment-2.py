"""US9335513B2/embodiment-2: miniature camera lens, 7 elements, 4.61 mm, f/7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 4.61 / 7

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.20616, 1.973, (1.544, 55.9)),  # 1
    (1.253346, 1.768, None),
    (14.477784, 0.769, (1.65, 21.4)),
    (11.572322, 0.568, None),
    (-41.40968, 0.992, (1.535, 56.3)),  # 5
    (39.630857, 0.114, None),
    (INF, 0.107, None),  # 7: stop
    (13.978532, 0.788, (1.544, 55.9)),
    (12.044478, 0.207, None),
    (2.424643, 1.206, (1.544, 55.9)),  # 10
    (-8.127308, 0.15, None),
    (4.298053, 0.6, (1.65, 21.4)),
    (1.921967, 0.647, None),
    (1.433808, 1.4, (1.544, 55.9)),
    (2.212476, 0.55, None),  # 15
    (INF, 0.4, (1.517, 64.2)),
    (INF, 0.904, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-0.880549, -1.73797e-03, 1.98684e-03, -3.90415e-04, 1.77097e-05, 0.0),
    2: (-2.13593, 9.54804e-02, -2.84402e-02, 2.24684e-03, 0.0, 0.0),
    3: (23.6465, 1.3498e-03, -2.46154e-04, -3.86078e-04, -3.23989e-06, 0.0),
    4: (-17.2132, -7.11759e-03, -1.03894e-03, 1.43932e-03, 0.0, 0.0),
    5: (50.0, -8.89742e-02, -7.98074e-03, 5.16887e-02, -2.66e-02, 0.0),
    6: (-100.0, -1.48314e-01, -8.84638e-02, 6.42e-01, -1.35568e+00, 0.0),
    8: (50.0, -3.13903e-02, -2.03299e+00, 1.53431e+01, -4.29502e+01, 0.0),
    9: (44.6152, -1.94943e-01, -1.41164e-02, 3.58467e-03, 2.91847e-02, 0.0),
    10: (-12.1157, -6.68441e-02, -1.8008e-02, -1.90471e-02, 0.0, 0.0),
    11: (31.4795, -9.15225e-02, 2.24093e-02, -3.57962e-03, 0.0, 0.0),
    12: (-24.7288, -7.78137e-02, 7.31816e-03, 3.47773e-03, -9.16531e-04, 0.0),
    13: (-11.61, -1.8051e-02, 6.90744e-04, -1.86583e-04, 6.83644e-06, -1.14494e-07),
    14: (-5.59566, -6.27769e-04, -3.48857e-04, 3.72209e-04, -3.16997e-05, 0.0),
    15: (-50.0, -3.90311e-03, -7.3543e-04, 3.8326e-04, -1.17201e-05, -1.12308e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9335513B2/embodiment-2")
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
