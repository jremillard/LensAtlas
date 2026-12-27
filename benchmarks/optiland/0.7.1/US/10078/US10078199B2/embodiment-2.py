"""US10078199B2/embodiment-2: miniature camera lens, 7 elements, 2.756 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 2.756 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (40.41249203, 3.042, (1.565, 58)),  # 1
    (6.586358416, 2.365, None),
    (18.46578026, 0.985, (1.565, 58)),
    (6.349922424, 4.301, None),
    (13.92765414, 24.086, (1.661, 20.4)),  # 5
    (8.464447443, 1.0, None),
    (INF, -0.778, None),  # 7: stop
    (10.59574021, 2.933, (1.565, 58)),
    (-8.048610938, 0.056, None),
    (37.98822909, 0.821, (1.514, 56.8)),  # 10
    (15.01553903, 0.146, None),
    (4.736016366, 7.04, (1.565, 58)),
    (8.559828064, 1.204, None),
    (3.955652734, 1.499, (1.583, 30.2)),
    (7.163997144, 1.0, None),  # 15
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.001, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (6.814651, 1.011494e-05, -2.880361e-07, 9.893337e-10, -2.698026e-11),
    2: (-0.4044649, -4.240339e-04, -2.039976e-07, 1.655061e-08, 3.710265e-10),
    3: (1.810518, 2.281695e-05, -4.509313e-07, 1.361977e-08, 6.249133e-10),
    4: (-0.3249122, 1.981622e-04, -1.264682e-06, -7.945038e-08, -3.031123e-09),
    5: (0.2976839, -1.660907e-04, 7.069433e-07, -5.011125e-09, 4.72374e-10),
    6: (-4.126956, 8.397415e-04, 3.113318e-05, -4.187825e-06, 1.070484e-07),
    8: (3.557145, 2.631122e-05, 2.527551e-05, -2.380965e-06, 9.365903e-09),
    9: (-7.074326, 6.727906e-05, 2.386804e-05, 5.198553e-07, -2.718609e-08),
    10: (41.08126, 9.412696e-04, -2.539142e-05, -7.323171e-07, -1.616325e-08),
    11: (-20.22664, -1.578524e-03, -1.053657e-05, 1.078326e-06, -5.315433e-08),
    12: (-0.9179888, -9.873721e-04, 8.710337e-06, 8.722141e-07, -3.611276e-08),
    13: (-24.62068, 1.977295e-04, -2.236006e-04, -1.000943e-05, 9.853105e-07),
    14: (-2.07854, -6.288823e-03, -1.613961e-04, -2.037892e-04, 1.899944e-05),
    15: (-5.474787, -3.464733e-03, -9.899436e-04, 1.004753e-04, 9.743928e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10078199B2/embodiment-2")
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
