"""USRE46711E/embodiment-10: miniature camera lens, 7 elements, 4.88 mm, f/2.15. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.88 / 2.15

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.238, None),  # 1: stop
    (2.54585, 0.566, (1.566, 61.1)),
    (18.4573, 0.254, None),
    (-67.4536, 0.27, (1.64, 23.3)),
    (6.8966, 0.238, None),  # 5
    (14.0792, 0.398, (1.544, 55.9)),
    (7.2544, 0.05, None),
    (3.3583, 0.391, (1.544, 55.9)),
    (24.159, 0.62, None),
    (-2.10166, 0.3, (1.64, 23.3)),  # 10
    (-3.0999, 0.07, None),
    (10.5584, 0.838, (1.544, 55.9)),
    (-1.96717, 0.402, None),
    (100.0, 0.613, (1.53, 55.8)),
    (1.41847, 0.84, None),  # 15
    (INF, 0.25, (1.517, 64.2)),
    (INF, 0.278, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.261987, -3.63978e-03, -3.09516e-03, 1.03902e-02, -1.97431e-02, 1.6007e-02, -5.53229e-03),
    3: (3.0, -2.79071e-02, 3.95639e-02, -3.70198e-02, -8.45516e-05, 1.62255e-02, -8.08778e-03),
    4: (0.0, -7.9506e-02, 9.01905e-02, -5.81773e-02, 5.72088e-03, 1.07101e-02, -5.4479e-03),
    5: (-92.0422, -5.548e-02, 5.13235e-02, -2.76094e-02, 7.40557e-03, -2.37428e-03, 5.2035e-04),
    6: (-2.83188, -2.96051e-02, -1.77213e-02, 7.58927e-03, -6.43235e-04, 0.0, 0.0),
    7: (0.62236, -5.49905e-02, 1.85625e-03, -6.56285e-03, 1.09821e-03, 0.0, 0.0),
    8: (-19.5196, -3.10114e-02, -1.91982e-02, 5.12567e-03, -7.72213e-04, -1.17845e-03, 4.6865e-04),
    9: (-20.0, -2.6112e-02, -2.68191e-02, 8.18832e-03, 2.0936e-04, -3.85316e-04, 1.37346e-04),
    10: (-1.44416, 1.05443e-01, -1.26072e-01, 6.70012e-02, -2.77086e-02, 8.16094e-03, -1.0529e-03),
    11: (-7.00358, 2.78749e-02, -4.36409e-02, 2.00423e-02, -7.2567e-03, 1.75013e-03, -1.58397e-04),
    12: (2.44764, -4.43411e-02, 2.32256e-02, -6.704e-03, 6.2204e-04, 3.43416e-05, -8.28303e-06),
    13: (-7.56032, -2.4927e-02, 1.35465e-03, 6.97483e-03, -2.49613e-03, 3.37937e-04, -1.7124e-05),
    14: (-1.0, -7.10947e-02, 1.19834e-02, -2.89486e-04, -4.57341e-05, -2.1036e-06, 3.65101e-07),
    15: (-5.83393, -2.94847e-02, 5.0495e-03, -5.66326e-04, 3.60309e-05, -1.42065e-06, 2.88039e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("USRE46711E/embodiment-10")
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
