"""US8934180B2/embodiment-5: miniature camera lens, 5 elements, 1.95 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 1.95 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.033, None),  # 1: stop
    (1.525, 0.386, (1.544, 55.9)),
    (-8.582, 0.126, None),
    (-5.792, 0.371, (1.544, 55.9)),
    (-1.705, 0.124, None),  # 5
    (-0.756, 0.235, (1.64, 23.3)),
    (-1.855, 0.1, None),
    (11.388, 0.372, (1.544, 55.9)),
    (-1.683, 0.03, None),
    (0.751, 0.4, (1.544, 55.9)),  # 10
    (0.519, 0.45, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.164, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-6.3759, 7.3145e-02, -8.1882e-01, 1.4701e+00, -8.3775e+00, 6.0383e-01, -2.4284e+00, 0.0),
    3: (-1.0, -5.6635e-01, -9.9107e-01, 6.1919e-01, -1.682e+00, -5.2268e+00, 4.5644e+00, 0.0),
    4: (42.131, -6.4812e-01, 1.8318e-01, -7.9932e+00, 2.9895e+01, -6.1855e+01, 5.1032e+01, 0.0),
    5: (-29.402, -1.1576e+00, 3.198e-01, -3.1887e-01, 7.9343e-01, 3.3108e-01, -1.0333e+00, 0.0),
    6: (-1.4645, -1.0988e+00, 1.8334e+00, -1.1691e+00, 6.8117e+00, -1.3033e+01, 8.2767e+00, 0.0),
    7: (-2.0698, -7.393e-01, 1.2322e+00, -1.1999e-01, -3.7829e-01, 3.3982e-01, 9.0467e-02, 0.0),
    8: (-50.0, 1.1857e+00, -4.0424e+00, 8.7039e+00, -1.2478e+01, 9.8189e+00, -3.2394e+00, 0.0),
    9: (-0.42359, 1.3545e+00, -1.6096e+00, 5.7426e-01, 3.4706e-01, -4.0731e-01, 1.3874e-01, -1.5753e-02),
    10: (-1.5493, -9.2564e-01, 1.0721e+00, -1.022e+00, 6.2624e-01, -2.1394e-01, 3.9632e-02, -3.8746e-03),
    11: (-3.2294, -3.3556e-01, 3.1934e-01, -2.6151e-01, 1.3098e-01, -3.9025e-02, 6.2807e-03, -4.0416e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8934180B2/embodiment-5")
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
