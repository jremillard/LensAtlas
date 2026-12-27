"""US12416790B2/embodiment-1: miniature camera lens, 5 elements, 2.85 mm, f/2.41. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.85 / 2.41

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.081, None),  # 1: stop
    (1.2341, 0.376, (1.545, 56.1)),
    (2.8719, 0.188, None),
    (4.8212, 0.193, (1.669, 19.5)),
    (3.4086, 0.076, None),  # 5
    (INF, 0.071, None),
    (-10.3961, 0.286, (1.544, 56)),
    (-3.2055, 0.527, None),
    (3.3501, 0.366, (1.669, 19.5)),
    (2.0698, 0.1, None),  # 10
    (0.8038, 0.386, (1.534, 55.9)),
    (0.7241, 0.396, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.319, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A28
    2: (-0.657873, 2.39615091e-02, 2.20639093e-01, -1.74895265e+00, 7.16523999e+00, -1.64611467e+01, 1.49164636e+01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (2.36477, -1.14935541e-01, -4.30876649e-02, -1.85796914e+00, 9.34641354e+00, -2.83395687e+01, 3.44700822e+01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (18.4668, -3.50145497e-01, 5.05908865e-01, -7.70758304e+00, 4.10568881e+01, -1.28428909e+02, 2.13812038e+02, -1.31317031e+02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (-8.58406, -1.65301969e-01, -2.62012438e-01, 2.72832868e+00, -1.62154825e+01, 5.14573299e+01, -7.95051305e+01, 5.06805407e+01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (-14.664, -1.26949871e-01, -7.28336704e-01, 6.58592176e+00, -2.76093108e+01, 7.2355736e+01, -1.08048852e+02, 8.27678942e+01, -2.58339836e+01, 0.0, 0.0, 0.0, 0.0, 0.0),
    8: (-3.19553, -1.18356934e-01, -1.20017457e+00, 6.95614663e+00, -2.07427786e+01, 3.7135245e+01, -3.44552649e+01, 1.33163526e+01, -8.11913527e-01, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (-45.4566, 4.26277944e-01, -1.79234723e+00, 4.47245703e+00, -8.96416707e+00, 1.25186484e+01, -1.17430638e+01, 7.13713286e+00, -2.653489e+00, 5.43365352e-01, -4.67164247e-02, 0.0, 0.0, 0.0),
    10: (-31.211, 9.33247289e-02, -4.67403683e-02, -5.58798456e-01, 1.0165356e+00, -9.94671428e-01, 6.72451214e-01, -3.32557464e-01, 1.16893949e-01, -2.69306385e-02, 3.56468255e-03, -2.02783365e-04, 0.0, 0.0),
    11: (-4.78551, -8.25906943e-01, 1.28900872e+00, -2.0218873e+00, 2.50499178e+00, -2.082524e+00, 1.1526764e+00, -4.32473213e-01, 1.10800448e-01, -1.91415605e-02, 2.13678483e-03, -1.39378432e-04, 4.03887897e-06, 0.0),
    12: (-3.47768, -6.00503859e-01, 9.76510918e-01, -1.40085056e+00, 1.50229176e+00, -1.11496225e+00, 5.74914431e-01, -2.09444545e-01, 5.43652024e-02, -1.00055292e-02, 1.27678644e-03, -1.07476102e-04, 5.36747341e-06, -1.20407369e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12416790B2/embodiment-1")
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
