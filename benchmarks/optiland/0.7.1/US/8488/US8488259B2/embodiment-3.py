"""US8488259B2/embodiment-3: miniature camera lens, 5 elements, 3.93 mm, f/2.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.93 / 2.25

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.63125, 0.599, (1.544, 55.9)),  # 1
    (-22.086, -0.011, None),
    (INF, 0.082, None),  # 3: stop
    (-8.4878, 0.26, (1.634, 23.8)),
    (8.1761, 0.055, None),  # 5
    (INF, 0.367, None),
    (-26.6794, 0.296, (1.634, 23.8)),
    (11.1687, -0.06, None),
    (INF, 0.251, None),
    (-2.9649, 1.07, (1.544, 55.9)),  # 10
    (-0.71345, -0.72, None),
    (INF, 0.893, None),
    (-6.048, 0.38, (1.53, 55.8)),
    (0.97011, 0.7, None),
    (INF, 0.3, (1.517, 64.2)),  # 15
    (INF, 0.633, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-7.84959, 2.21378e-01, -2.17744e-01, 2.17989e-01, -1.622e-01, 4.67578e-02, -1.7531e-02),
    2: (-36.916, -9.8154e-03, 6.35501e-02, -2.73477e-01, 4.14558e-01, -3.5364e-01, 1.17914e-01),
    4: (-13.8301, 3.20754e-02, -3.39326e-03, 2.82456e-01, -9.86176e-01, 1.4067e+00, -6.97772e-01),
    5: (-77.5471, 2.16132e-02, -5.6182e-02, 2.49286e-01, -4.94724e-01, 4.62753e-01, -1.6352e-01),
    7: (0.0000000000000105096, -2.85368e-01, -2.03409e-01, 3.04297e-01, -4.63269e-01, 3.10329e-01, 0.0),
    8: (-0.000000000000000144693, -1.5052e-01, -1.00506e-01, 1.46708e-01, -4.8144e-02, 1.36827e-02, 0.0),
    10: (4.03346, 3.27071e-02, 9.14137e-02, -2.1588e-01, 2.92429e-01, -1.7081e-01, 3.763e-02),
    11: (-3.4242, -1.71403e-01, 1.62923e-01, -1.32312e-01, 6.97642e-02, -1.45909e-02, 5.99707e-04),
    13: (-209.657, -2.90691e-02, -2.7157e-02, 1.24777e-02, -9.82661e-04, -1.60771e-04, 1.9995e-05),
    14: (-8.36861, -6.8026e-02, 2.03467e-02, -6.93061e-03, 1.62716e-03, -2.13614e-04, 1.16994e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 7, 4: 10, 5: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8488259B2/embodiment-3")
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
