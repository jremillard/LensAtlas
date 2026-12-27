"""US9733456B1/embodiment-8: miniature camera lens, 6 elements, 6.785 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.785 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.056, None),  # 1: stop
    (7.914124021, 0.466, (1.545, 55.96)),
    (15.96312508, 0.0, None),
    (INF, 0.225, None),
    (-1863.464836, 1.086, (1.545, 55.96)),  # 5
    (-4.587718806, 0.1, None),
    (12.60139921, 0.533, (1.642, 22.46)),
    (4.396241854, 0.723, None),
    (16.40726488, 1.093, (1.545, 55.96)),
    (14.81139758, 0.839, None),  # 10
    (-9.820816949, 1.6, (1.545, 55.96)),
    (-1.915013722, 0.1, None),
    (5.028657695, 1.284, (1.584, 29.88)),
    (1.628768791, 1.326, None),
    (INF, 0.5, (1.517, 64.13)),  # 15
    (INF, 1.1, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    2: (-32.51897, 1.387821e-03, -8.061239e-03, 4.297746e-03, -1.829323e-03, 4.249745e-04, -4.742046e-05, 2.334314e-06, 1.181646e-09),
    3: (0.0, -1.902883e-02, 3.358236e-03, -6.634217e-03, 4.814405e-03, -1.749007e-03, 3.273181e-04, -2.397684e-05, 0.0),
    5: (0.0, -1.004873e-02, -6.662277e-04, -1.173955e-03, 1.262369e-03, -4.434781e-04, 7.504236e-05, -4.930503e-06, 0.0),
    6: (0.0, 9.144652e-03, -1.005405e-02, 5.140089e-03, -1.934947e-03, 4.462035e-04, -5.759917e-05, 3.17047e-06, 0.0),
    7: (0.0, -9.914364e-03, -1.905832e-03, 1.250477e-03, -6.163814e-04, 1.47057e-04, -1.739188e-05, 8.365674e-07, 0.0),
    8: (-1.598778, -2.220454e-02, 6.690821e-03, -2.177368e-03, 4.444854e-04, -5.627847e-05, 4.06818e-06, -1.25608e-07, 0.0),
    9: (0.0, -1.517684e-02, 2.231441e-03, -7.967423e-04, 2.209521e-04, -3.92654e-05, 3.726493e-06, -1.372939e-07, 0.0),
    10: (0.0, -1.255295e-02, 1.217413e-03, -2.695223e-04, 2.801543e-05, -2.552124e-06, 1.152588e-07, -1.77181e-11, 0.0),
    11: (-64.51209, -1.163369e-02, 2.736142e-03, -7.444504e-04, 1.436861e-04, -1.840858e-05, 1.241058e-06, -3.178831e-08, 0.0),
    12: (-1.422808, 1.278619e-02, -3.528656e-03, 4.231395e-04, -1.731753e-05, -1.423564e-06, 1.892399e-07, -5.512679e-09, 0.0),
    13: (-36.30336, 2.452071e-03, -1.759418e-03, 2.824137e-04, -2.635283e-05, 1.435422e-06, -4.240048e-08, 5.232682e-10, 0.0),
    14: (-4.226964, -4.217515e-03, 2.265615e-04, -7.945493e-06, 5.827121e-08, 4.671497e-09, -1.445768e-10, 1.263486e-12, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9733456B1/embodiment-8")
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
