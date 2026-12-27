"""US9279960B2/embodiment-7: miniature camera lens, 6 elements, 4.06 mm, f/2.15. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.06 / 2.15

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.284, None),  # 1: stop
    (1.69, 0.616, (1.57, 57)),
    (20.184, 0.053, None),
    (3.124, 0.18, (1.66, 20)),
    (1.86, 0.692, None),  # 5
    (-63.505, 0.299, (1.66, 20)),
    (28.945, 0.211, None),
    (-3.533, 0.401, (1.57, 57)),
    (-4.28, 0.05, None),
    (19.499, 0.752, (1.57, 57)),  # 10
    (-88.302, 0.05, None),
    (1.557, 0.8, (1.57, 57)),
    (1.451, 0.6, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.289, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.89393, -1.8268e-02, -1.9705e-02, 2.2302e-02, -6.2155e-02, 5.7357e-02, -2.7041e-02, 0.0),
    3: (-1.0, 5.7053e-03, 1.0203e-02, -1.9756e-04, -5.4348e-02, 5.9614e-02, -2.4544e-02, 0.0),
    4: (-1.0, -5.1438e-02, 8.0476e-02, -1.2866e-02, -8.6134e-02, 1.0167e-01, -3.4813e-02, 0.0),
    5: (-2.889, -6.5785e-04, 6.8381e-02, 2.3556e-02, -8.1402e-02, 7.3324e-02, -6.9998e-03, 2.9534e-03),
    6: (-20.0, -8.4019e-02, -9.7969e-02, 1.7443e-01, -2.4446e-01, 1.7211e-01, -4.713e-02, -1.9302e-03),
    7: (-1.0, -4.9547e-02, -1.1128e-01, 1.7026e-01, -1.4271e-01, 5.9724e-02, -4.4581e-03, 0.0),
    8: (-0.88724, -7.1687e-02, 7.1146e-02, -1.7992e-02, 3.3787e-03, -5.0036e-04, -1.0062e-04, 0.0),
    9: (2.1241, -1.0798e-01, 9.3176e-02, -7.822e-02, 5.5664e-02, -2.0247e-02, 3.4519e-03, -2.3267e-04),
    10: (-20.0, 1.1496e-01, -1.3373e-01, 7.4071e-02, -2.7691e-02, 5.8036e-03, -4.9026e-04, 0.0),
    11: (-20.0, 7.5613e-02, -5.486e-02, 1.4959e-02, -2.4684e-03, 1.9158e-04, 3.9092e-06, -1.2026e-06),
    12: (-3.5627, -7.1326e-02, -5.3845e-03, 8.328e-03, -1.9624e-03, 2.1666e-04, -1.1666e-05, 2.3936e-07),
    13: (-1.351, -1.2444e-01, 3.6582e-02, -9.5893e-03, 1.9037e-03, -2.3369e-04, 1.5347e-05, -4.1236e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9279960B2/embodiment-7")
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
