"""US9097877B2/embodiment-2: miniature camera lens, 5 elements, 2.62 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.62 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.854, 0.334, (1.544, 55.9)),  # 1
    (1079.232, -0.035, None),
    (INF, 0.271, None),  # 3: stop
    (3.254, 0.402, (1.544, 55.9)),
    (-10.0, 0.195, None),  # 5
    (-0.885, 0.505, (1.544, 55.9)),
    (-0.832, 0.035, None),
    (-2.889, 0.3, (1.64, 23.3)),
    (10.0, 0.05, None),
    (1.14, 0.724, (1.544, 55.9)),  # 10
    (1.395, 0.7, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.325, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-7.2632, -9.2262e-02, -2.4628e-01, 5.4802e-01, -1.6062e+00, -3.556e+00, 1.5332e+01, -1.4629e+01),
    2: (1.0, -2.7512e-01, -3.6065e-01, 3.5946e-01, 3.7415e-01, -3.4914e+00, 4.1866e+00, 1.1871e+00),
    4: (1.5598, -2.1548e-01, -4.037e-01, -2.4829e-02, -1.2894e+00, 3.172e-01, 3.0033e+00, -2.4468e+00),
    5: (5.0, 3.4078e-02, -2.9418e-01, -2.449e-01, -2.5981e-02, 2.8358e-01, 7.9503e-02, -3.6641e-01),
    6: (-3.6515, -5.2746e-02, 2.7298e-02, -1.0722e-01, 1.2856e-01, 9.4731e-02, 1.0074e-01, -1.2094e-01),
    7: (-0.6802, -1.019e-01, 1.0476e-01, -4.7345e-02, 1.9267e-02, 6.2094e-02, 6.362e-02, 4.3798e-02),
    8: (-1.0, -4.1959e-01, -5.9795e-02, 1.5162e-01, 9.8882e-02, 2.4694e-02, -1.1548e-02, -2.777e-02),
    9: (-10.0, -3.8416e-01, 1.3681e-01, 2.1735e-02, 1.6792e-02, 3.8128e-04, -6.2648e-03, -9.4264e-05),
    10: (-6.0111, -2.2642e-02, -1.0449e-01, 8.5306e-02, -2.993e-02, 3.7528e-03, 0.0, 0.0),
    11: (-1.8915, -1.0441e-01, 1.8761e-02, -4.7376e-04, -6.1126e-04, 5.5069e-05, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9097877B2/embodiment-2")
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
