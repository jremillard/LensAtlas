"""US11340430B2/embodiment-10: miniature camera lens, 9 elements, 6.77 mm, f/2.23. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.77 / 2.23

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.6, None),  # 1: stop
    (2.044, 1.039, (1.545, 56.1)),
    (-14.016, 0.03, None),
    (-15.964, 0.3, (1.639, 23.5)),
    (15.778, 0.039, None),  # 5
    (10.937, 0.3, (1.639, 23.5)),
    (30.884, 0.035, None),
    (11.624, 0.22, (1.611, 23.5)),
    (4.849, 0.261, None),
    (5.004, 0.248, (1.607, 26.6)),  # 10
    (2.803, 0.173, None),
    (INF, 0.366, None),
    (57.412, 0.26, (1.705, 14)),
    (8.265, 0.064, None),
    (-33.6, 0.28, (1.72, 14.5)),  # 15
    (-7.652, 0.474, None),
    (-13.192, 0.388, (1.72, 14.5)),
    (-11.507, 0.787, None),
    (-2.85, 0.385, (1.544, 56)),
    (-9.027, 0.3, None),  # 20
    (INF, 0.145, (1.517, 64.2)),
    (INF, 0.409, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.21455, -1.0587e-03, 1.7954e-04, 6.5289e-04, -1.5093e-03, 8.8598e-04, -1.8626e-04, 0.0),
    3: (0.0, 3.8955e-03, 2.2625e-03, 2.4203e-03, -1.3581e-02, 1.7235e-02, -8.9826e-03, 1.6702e-03),
    4: (0.0, 1.325e-03, -3.4154e-03, 1.7707e-02, -3.0823e-02, 2.7926e-02, -1.2664e-02, 2.2446e-03),
    5: (0.0, -1.0943e-02, 5.289e-03, 4.3921e-02, -9.8465e-02, 8.6796e-02, -3.6591e-02, 6.0556e-03),
    6: (0.0, 1.1868e-03, -1.2929e-02, 4.7443e-02, -9.0564e-02, 8.3179e-02, -3.7062e-02, 6.305e-03),
    7: (90.0, 2.7877e-02, -5.7641e-02, 6.4891e-02, -2.9053e-02, 2.8009e-03, 9.0079e-04, 0.0),
    8: (55.976, -1.7391e-02, 1.4229e-01, -1.7583e-01, 1.5915e-01, -8.3667e-02, 1.7563e-02, 0.0),
    9: (-77.649, -8.6831e-03, 1.9593e-01, -1.7975e-01, 8.0674e-02, 2.3655e-02, -2.2895e-02, 0.0),
    10: (1.5268, -2.0898e-01, 3.6848e-01, -3.4628e-01, 2.2341e-01, -6.5324e-02, 8.1605e-03, 0.0),
    11: (2.5259, -1.9368e-01, 2.8644e-01, -3.187e-01, 2.4679e-01, -1.3129e-01, 3.81e-02, 0.0),
    13: (90.0, -2.0101e-01, 1.2261e-01, -3.6296e-01, 4.5511e-01, -4.4706e-01, 2.6143e-01, -6.1003e-02),
    14: (30.317, -4.0787e-01, 4.6826e-01, -6.2425e-01, 6.3772e-01, -4.6238e-01, 2.0883e-01, -4.0014e-02),
    15: (83.964, -3.128e-01, 5.1197e-01, -3.9023e-01, 1.765e-01, -4.8385e-02, 7.4845e-03, -5.6141e-04),
    16: (8.9749, -9.0018e-02, 2.0541e-01, -1.6515e-01, 7.6305e-02, -2.1223e-02, 3.2894e-03, -2.4356e-04),
    17: (52.114, -5.9838e-02, -8.9358e-04, -3.5428e-03, 1.1957e-02, -7.0308e-03, 1.5848e-03, -1.2261e-04),
    18: (6.1307, -3.1991e-02, -2.7744e-02, 2.3298e-02, -9.3488e-03, 2.4191e-03, -4.4932e-04, 4.2024e-05),
    19: (0.59531, -2.2128e-02, -2.7022e-02, 2.1255e-02, -3.5515e-03, -9.4594e-04, 4.0018e-04, -3.7815e-05),
    20: (12.094, -6.5803e-02, 3.8764e-03, 2.9479e-03, -1.2906e-04, -3.1843e-04, 7.1653e-05, -4.3901e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 13, 7: 15, 8: 17, 9: 19}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11340430B2/embodiment-10")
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
