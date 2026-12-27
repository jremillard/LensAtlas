"""US9482844B2/embodiment-10: miniature camera lens, 5 elements, 3.76 mm, f/2.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.76 / 2.06

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.334, None),  # 1: stop
    (1.402, 0.633, (1.544, 55.9)),
    (15.563, 0.03, None),
    (11.047, 0.25, (1.639, 23.5)),
    (2.563, 0.349, None),  # 5
    (18.373, 0.26, (1.639, 23.5)),
    (14.878, 0.336, None),
    (-4.568, 0.643, (1.544, 55.9)),
    (-1.29, 0.569, None),
    (-21.039, 0.322, (1.544, 55.9)),  # 10
    (1.496, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.287, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-4.2039, 1.9047e-01, -9.0453e-02, 1.5325e-01, -3.4586e-01, 4.9613e-01, -2.7585e-01, 0.0),
    3: (83.188, -2.9674e-01, 1.0468e+00, -1.6318e+00, 1.4468e+00, -1.1081e+00, 4.3784e-01, 0.0),
    4: (-76.21, -3.4885e-01, 1.4228e+00, -2.6638e+00, 3.3134e+00, -2.9818e+00, 1.2262e+00, 0.0),
    5: (-12.084, -2.3087e-02, 5.3438e-01, -1.1724e+00, 2.1108e+00, -2.2345e+00, 1.061e+00, 0.0),
    6: (-93.234, -2.613e-01, 3.4606e-02, 7.7821e-02, -2.6496e-01, 6.2434e-01, -3.6078e-01, 0.0),
    7: (-97.081, -1.7829e-01, -9.2419e-03, 9.2797e-02, -1.293e-01, 2.0617e-01, -9.41e-02, 0.0),
    8: (6.5162, 2.2195e-02, -1.7825e-02, -1.8026e-02, 7.5121e-02, -5.3691e-02, 1.4046e-02, -1.1628e-03),
    9: (-6.1993, -2.0718e-01, 2.9375e-01, -3.1188e-01, 2.5013e-01, -1.1487e-01, 2.6579e-02, -2.4417e-03),
    10: (-15.001, -2.6035e-01, 1.9659e-01, -1.0158e-01, 3.5846e-02, -7.5778e-03, 8.5433e-04, -3.9516e-05),
    11: (-9.1931, -1.3385e-01, 7.7089e-02, -3.2512e-02, 8.6901e-03, -1.4319e-03, 1.3097e-04, -4.9582e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9482844B2/embodiment-10")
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


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


lens = build(ROWS, EPD)
out = {"f": value(lens.paraxial.f2())}
# From surface 11, the last one with power.
out["bf"] = paraxial_focus(lens) + sum(thickness for _, thickness, _ in ROWS[10:-1])
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
