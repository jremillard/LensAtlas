"""US10502933B2/embodiment-3: miniature camera lens, 7 elements, 4.665 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 4.665 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (31.87773608, 0.734, (2.001, 29.13)),  # 1
    (7.525338636, 7.03, None),
    (-14.01928645, 15.48, (2.002, 19.32)),
    (-13.35236717, 5.668, None),
    (INF, 2.398, None),  # 5: stop
    (33.83858873, 4.776, (1.517, 64.2)),
    (-7.992652506, 0.229, None),
    (-24.75687104, 2.554, (2.002, 19.32)),
    (13.44578513, 0.401, None),
    (19.01331691, 2.765, (1.517, 64.2)),  # 10
    (-17.75918235, 6.469, None),
    (10.90509822, 5.107, (1.731, 40.5)),
    (-112.1544402, 1.316, None),
    (-14.96225569, 2.587, (1.821, 24.06)),
    (-21.60690687, 1.297, None),  # 15
    (INF, 1.4, (1.517, 64.2)),
    (INF, 0.666, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (3.038473, 0.0, 0.0, 0.0, 0.0),
    2: (0.3263032, 0.0, 0.0, 0.0, 0.0),
    3: (1.730655, 5.910836e-05, -5.592292e-07, 3.401277e-08, 0.0),
    4: (0.04464327, 5.202189e-05, 1.34632e-07, 9.770012e-10, -8.329091e-12),
    6: (-43.8953, -5.0201e-05, -1.026106e-05, 6.166745e-07, -1.855564e-08),
    7: (-0.3024805, 6.248803e-04, -1.014509e-05, -1.517314e-07, 0.0),
    8: (0.0, 1.539911e-04, -6.796946e-06, -1.946787e-07, 0.0),
    9: (0.0, -2.201098e-04, -4.711901e-06, -1.119655e-08, 0.0),
    10: (0.0, -9.938403e-05, -8.412099e-07, -1.490267e-07, 0.0),
    11: (0.0, -7.126291e-05, -2.093408e-07, -1.439215e-07, 0.0),
    12: (0.0, 1.03827e-04, -3.648193e-07, 8.142455e-09, 0.0),
    13: (0.0, 2.445197e-04, 6.37788e-07, -3.799621e-08, 0.0),
    14: (0.0, 1.275777e-03, -3.578605e-05, 4.108349e-07, -1.879549e-09),
    15: (0.0, 2.045753e-03, -4.615934e-05, 2.427116e-07, 8.70823e-10),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10502933B2/embodiment-3")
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
