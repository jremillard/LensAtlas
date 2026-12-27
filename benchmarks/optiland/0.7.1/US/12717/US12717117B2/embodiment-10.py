"""US12717117B2/embodiment-10: miniature camera lens, 6 elements, 2.37 mm, f/2.41. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.37 / 2.41

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.113, None),  # 1: stop
    (-1.0472, 0.673, (1.545, 56.1)),
    (-1.2221, 0.073, None),
    (-2.0904, 0.8, (1.544, 56)),
    (-1.2765, 0.09, None),  # 5
    (INF, 0.01, None),
    (INF, 2.94, (1.835, 42.7)),
    (INF, 0.01, None),
    (INF, 0.279, None),
    (-3.2483, 0.22, (1.686, 18.4)),  # 10
    (4.4694, 0.099, None),
    (5.4759, 1.044, (1.544, 56)),
    (-3.2501, 0.1, None),
    (-16.7187, 0.847, (1.544, 56)),
    (-1.2008, 0.03, None),  # 15
    (2.2947, 0.597, (1.534, 55.9)),
    (1.14, 0.592, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.087, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    2: (-3.40617, -1.402838e-01, 2.5641056e+00, -1.915939e+01, 7.5382612e+01, -1.4550756e+02, 1.0550909e+02, 0.0, 0.0),
    3: (-8.97412, 5.1510054e-01, -5.5796486e-01, 5.4370894e-01, -1.2053294e+00, 1.1068161e+00, -3.7491723e-01, 0.0, 0.0),
    4: (-69.3632, 1.7492311e-01, -7.6061001e-02, 2.1841895e-01, -4.3569172e+00, 1.0599514e+01, -9.1178826e+00, 0.0, 0.0),
    5: (0.21818, 4.5328209e-02, -1.4702397e-01, 5.7304092e-01, -1.1474699e+00, 1.1415094e+00, -4.9977905e-01, 0.0, 0.0),
    10: (-14.8348, -4.2882223e-02, 1.89353e-02, 2.0207189e-01, -3.1144535e-01, 2.2980556e-01, -9.9563389e-02, 2.4585514e-02, -2.6780496e-03),
    11: (-1.60163, -1.9936306e-02, -5.6930878e-02, 1.2856931e-01, -6.6761576e-02, 2.441846e-03, 6.6455393e-03, -1.3637565e-03, 0.0),
    12: (-4.72293, 4.012287e-02, -8.1622041e-02, 1.010088e-01, -5.6924297e-02, 1.6143591e-02, -2.1244427e-03, 8.8163231e-05, 0.0),
    13: (-1.20765, 2.4621764e-02, 9.7443875e-03, -1.0490761e-03, -9.2135965e-03, 4.8268465e-03, -6.6442727e-04, 0.0, 0.0),
    14: (-90.0, 7.9769202e-02, 4.9274195e-02, -1.383586e-01, 1.1714588e-01, -5.3127334e-02, 1.3597877e-02, -1.8555862e-03, 1.0527554e-04),
    15: (-2.89251, 6.4735111e-03, 1.0524632e-01, -1.3069146e-01, 8.1499735e-02, -2.4728699e-02, 3.2365981e-03, -6.9557355e-05, -1.2918826e-05),
    16: (-0.480077, -2.683436e-01, 5.9272735e-02, 4.8194056e-02, -3.6143959e-02, 1.0623172e-02, -1.5262554e-03, 8.7373344e-05, 0.0),
    17: (-5.74303, -3.3646448e-01, 1.5879557e-01, -1.2937976e-02, -2.15184e-02, 1.1370039e-02, -2.7198137e-03, 3.3556734e-04, -1.7175834e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 10, 4: 12, 5: 14, 6: 16}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12717117B2/embodiment-10")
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
