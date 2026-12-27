"""US11372204B2/embodiment-2: miniature camera lens, 6 elements, 6.83 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 6.83 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.615, None),  # 1
    (1.973, 1.285, (1.544, 55.9)),
    (-6.83, 0.04, None),
    (-25.51, 0.2, (1.669, 19.4)),
    (5.696, 0.131, None),  # 5
    (INF, 0.689, None),  # 6: stop
    (4.438, 0.23, (1.669, 19.4)),
    (2.389, 0.493, None),
    (-14.571, 0.417, (1.669, 19.4)),
    (-5.386, 0.04, None),  # 10
    (-4.242, 0.24, (1.544, 55.9)),
    (-109.504, 1.0, None),
    (-4.725, 0.66, (1.54, 40)),
    (-9.32, 0.2, None),
    (INF, 0.21, (1.517, 64.2)),  # 15
    (INF, 0.416, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.2714, -2.5209e-03, -2.3753e-03, 2.2495e-03, -2.2923e-03, 3.7669e-04, 0.0, 0.0),
    3: (18.392, 1.0705e-01, -1.755e-01, 1.3658e-01, -5.0317e-02, 7.5011e-03, 0.0, 0.0),
    4: (16.681, 1.1443e-01, -1.6204e-01, 6.3776e-02, 4.5784e-02, -4.2749e-02, 9.2556e-03, 0.0),
    5: (-60.368, 7.6355e-02, -6.5789e-02, 3.3469e-03, 5.2292e-02, -3.9042e-02, 7.8637e-03, 0.0),
    7: (-90.0, 3.0865e-02, -9.1291e-02, 5.0813e-01, -1.0001e+00, 1.2304e+00, -8.9687e-01, 2.6369e-01),
    8: (-2.4337, -1.3973e-01, 3.2441e-01, -3.3373e-01, 4.7082e-01, -2.5989e-01, 0.0, 0.0),
    9: (55.903, -2.5908e-01, 2.6792e-01, -6.11e-01, 8.1829e-01, -3.6462e-01, 0.0, 0.0),
    10: (-33.314, -6.4492e-01, 1.4051e+00, -7.7642e-01, -3.3804e+00, 7.031e+00, -5.1781e+00, 1.355e+00),
    11: (12.89, -6.654e-01, 1.9962e+00, -1.556e+00, -3.5264e+00, 8.2127e+00, -6.1904e+00, 1.6475e+00),
    12: (-90.0, -8.3829e-02, 3.2643e-01, -5.9905e-01, 5.5924e-01, -2.7738e-01, 6.635e-02, -5.3591e-03),
    13: (-90.0, -7.1821e-02, 4.9705e-02, -6.2464e-03, -3.7122e-03, 1.7604e-03, -3.0319e-04, 1.9062e-05),
    14: (-68.195, -1.4915e-02, -3.0049e-02, 3.0698e-02, -1.322e-02, 3.1679e-03, -4.0087e-04, 2.037e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11372204B2/embodiment-2")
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
