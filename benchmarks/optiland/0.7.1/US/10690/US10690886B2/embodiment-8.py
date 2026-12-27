"""US10690886B2/embodiment-8: miniature camera lens, 7 elements, 3.93 mm, f/1.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.93 / 1.75

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.352, None),  # 1: stop
    (2.0, 0.545, (1.545, 56.1)),
    (5.429, 0.035, None),
    (3.8, 0.25, (1.544, 56)),
    (5.359, 0.258, None),  # 5
    (-8.473, 0.25, (1.671, 19.3)),
    (8.819, 0.075, None),
    (4.406, 0.587, (1.544, 56)),
    (58.082, 0.25, None),
    (3.442, 0.28, (1.671, 19.3)),  # 10
    (3.64, 0.202, None),
    (-100.0, 0.509, (1.544, 56)),
    (-1.597, 0.483, None),
    (-5.054, 0.308, (1.544, 56)),
    (1.583, 0.4, None),  # 15
    (INF, 0.24, (1.517, 64.2)),
    (INF, 0.366, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.14577, 4.7719e-03, 4.1006e-03, 1.8622e-02, -1.3276e-01, 3.9764e-01, -6.0772e-01, 5.0764e-01, -2.1948e-01, 3.7739e-02),
    3: (13.07, -6.3521e-03, -4.4205e-01, 1.1992e+00, -1.3032e+00, -2.4101e-01, 2.384e+00, -2.8126e+00, 1.472e+00, -3.0149e-01),
    4: (-4.1169, -1.0473e-02, -4.9958e-01, 8.7994e-01, 5.5762e-01, -4.6408e+00, 8.3705e+00, -7.6337e+00, 3.6112e+00, -7.0199e-01),
    5: (-14.657, 1.5824e-02, -3.8052e-01, 8.4779e-01, -1.1249e+00, 7.7655e-01, 1.3654e-01, -6.4032e-01, 3.9574e-01, -6.8439e-02),
    6: (10.0, 2.606e-02, -1.6501e-01, -5.593e-01, 3.6512e+00, -9.2295e+00, 1.33e+01, -1.1344e+01, 5.3411e+00, -1.0757e+00),
    7: (-83.933, 7.8693e-02, -3.4014e-01, 2.7757e-01, 7.034e-01, -2.3772e+00, 3.2505e+00, -2.4729e+00, 1.0437e+00, -1.933e-01),
    8: (-17.359, 2.2581e-02, -2.6925e-01, 6.9934e-01, -1.7455e+00, 3.1639e+00, -3.7341e+00, 2.601e+00, -9.3473e-01, 1.2878e-01),
    9: (-92.502, -1.5025e-01, 1.1637e-01, -2.8387e-01, 4.999e-01, -7.9347e-01, 8.9228e-01, -6.1979e-01, 2.3864e-01, -3.8839e-02),
    10: (-16.355, -2.1843e-01, 2.3926e-01, -6.7855e-01, 1.5002e+00, -2.2718e+00, 2.1451e+00, -1.2082e+00, 3.7742e-01, -5.1092e-02),
    11: (-63.79, -5.8513e-02, -2.9638e-01, 6.6926e-01, -9.0108e-01, 8.0691e-01, -4.8996e-01, 1.9361e-01, -4.428e-02, 4.4187e-03),
    12: (90.0, -9.9927e-03, -1.8576e-01, 1.4779e-01, 1.3761e-01, -3.3518e-01, 2.7719e-01, -1.2428e-01, 2.98e-02, -2.9462e-03),
    13: (-7.4335, -4.4089e-02, -2.4642e-02, 2.2696e-02, 4.4389e-02, -6.1047e-02, 3.316e-02, -9.4669e-03, 1.3999e-03, -8.459e-05),
    14: (0.87892, -1.812e-01, -6.3077e-02, 2.6045e-01, -2.6538e-01, 1.4475e-01, -4.5529e-02, 8.2593e-03, -8.0439e-04, 3.2633e-05),
    15: (-4.9151, -2.1611e-01, 1.6442e-01, -8.7217e-02, 3.0983e-02, -7.3336e-03, 1.1151e-03, -1.0054e-04, 4.4096e-06, -4.4802e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10690886B2/embodiment-8")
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
