"""US12761451B2/embodiment-7: wide-angle lens, 6 elements, 1.56 mm, f/2.15. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 1.56 / 2.15

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.319, 0.371, (1.511, 56.8)),  # 1
    (0.8483, 0.489, None),
    (2.3973, 0.89, (1.686, 18.4)),
    (3.542, 0.167, None),
    (INF, 0.021, None),  # 5: stop
    (8.438, 0.715, (1.523, 58.7)),
    (-2.1231, 0.2, None),
    (INF, 0.191, None),
    (6.9331, 0.755, (1.544, 56)),
    (-4.2928, 0.155, None),  # 10
    (-0.8924, 0.36, (1.697, 16.3)),
    (-1.3769, 0.03, None),
    (1.0316, 0.931, (1.544, 56)),
    (3.058, 0.55, None),
    (INF, 0.3, (1.517, 64.2)),  # 15
    (INF, 0.58, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-2.95708, -4.9998068e-02, 2.0020338e-02, -3.4686916e-03, 2.4356823e-04, 0.0, 0.0, 0.0),
    2: (-0.952203, -1.1628791e-01, -2.8557219e-02, -5.660709e-02, 1.1717992e-01, -3.8618873e-02, 0.0, 0.0),
    3: (-4.46639, 2.6898816e-02, -7.844636e-02, 1.1009655e-01, -3.0695358e-02, -4.5218162e-03, 0.0, 0.0),
    4: (-23.5647, 2.4291926e-01, 2.1195322e-01, 1.5201832e-01, 2.0694272e-01, 9.3999295e-01, 0.0, 0.0),
    6: (-6.78476, 1.4306357e-01, -1.5851677e-01, 3.6393505e+00, -1.9523966e+01, 5.2474749e+01, -5.5962825e+01, 0.0),
    7: (-33.313, -5.1805151e-01, 1.5568122e+00, -4.0744478e+00, 7.0510162e+00, -7.0668044e+00, 3.2803554e+00, 0.0),
    9: (1.0, -1.6484173e-01, 2.8847043e-01, -1.9779697e-01, 5.5845124e-02, 4.401139e-03, -5.1395004e-03, 0.0),
    10: (-9.22178, -5.5573143e-01, 1.1694051e+00, -1.6826137e+00, 1.5693647e+00, -8.6858547e-01, 2.6047735e-01, -3.2581654e-02),
    11: (-0.878739, 7.461816e-01, -6.9251114e-01, 3.4965726e-01, -8.469987e-02, -2.6882717e-02, 3.0539672e-02, -6.8150426e-03),
    12: (-0.643893, 5.3338015e-01, -4.7141305e-01, 2.8543189e-01, -1.3935639e-01, 5.0653856e-02, -1.0434088e-02, 8.5934166e-04),
    13: (-1.08082, -2.2238162e-01, 1.1783361e-01, -4.5572337e-02, 9.3405529e-03, -9.0183977e-04, 2.924864e-05, 4.0656482e-07),
    14: (-1.35987, -3.9225459e-02, 2.321506e-02, -1.0994177e-02, 2.8314865e-03, -4.0849329e-04, 2.9544185e-05, -7.8193728e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12761451B2/embodiment-7")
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
