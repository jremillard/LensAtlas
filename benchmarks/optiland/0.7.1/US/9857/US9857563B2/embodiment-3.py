"""US9857563B2/embodiment-3: miniature camera lens, 6 elements, 5.71 mm, f/2.48. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 5.71 / 2.48

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.048, 0.811, (1.544, 55.9)),  # 1
    (-6.35, -0.045, None),
    (INF, 0.141, None),  # 3: stop
    (97.465, 0.738, (1.584, 28.2)),
    (4.071, 0.2, None),  # 5
    (-40.817, 0.239, (1.66, 20.4)),
    (3.204, 0.322, None),
    (7.595, 0.951, (1.639, 23.5)),
    (-3.843, 0.041, None),
    (-10.667, 0.263, (1.639, 23.5)),  # 10
    (15.169, 1.0, None),
    (100.0, 0.404, (1.515, 56.5)),
    (3.842, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.281, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.22857, -7.3717e-03, -1.9087e-03, -5.0346e-03, 1.5486e-03, -1.0236e-03, 0.0, 0.0),
    2: (-67.134, -2.8461e-03, -2.9413e-02, 3.3842e-02, -1.7973e-02, 3.4189e-03, 0.0, 0.0),
    4: (90.0, 6.8087e-03, -5.3022e-02, 6.7998e-02, -2.5324e-02, -1.1036e-03, 2.2119e-03, 0.0),
    5: (12.779, -5.8402e-02, -5.6754e-02, 1.8697e-01, -2.9249e-01, 2.1121e-01, -9.2786e-02, 0.0),
    6: (-90.0, 6.2217e-02, 4.8993e-02, -1.4463e-01, 1.3948e-01, -2.4904e-01, 2.4224e-01, -1.1532e-01),
    7: (-2.7254, 8.6996e-02, 1.5347e-01, -2.2148e-01, 8.8552e-02, -1.0975e-02, 0.0, 0.0),
    8: (-90.0, -2.5374e-02, 7.1185e-02, -7.0144e-02, 4.2304e-02, -8.5424e-03, 0.0, 0.0),
    9: (-65.068, -1.259e-01, 3.0115e-02, 2.8319e-02, -1.4039e-01, 1.693e-01, -9.0076e-02, 1.8377e-02),
    10: (62.978, 7.1611e-02, -2.5572e-01, 3.2218e-01, -3.5585e-01, 2.931e-01, -1.4081e-01, 2.7763e-02),
    11: (90.0, 3.1635e-02, -4.6334e-02, -4.3309e-02, 1.2157e-01, -9.2802e-02, 3.0778e-02, -3.8432e-03),
    12: (-66.64, -1.601e-01, 1.4707e-01, -1.7303e-01, 1.2273e-01, -4.481e-02, 8.1131e-03, -5.8075e-04),
    13: (-90.0, -2.1763e-02, -4.576e-02, 3.1148e-02, -1.4583e-02, 5.0716e-03, -1.0097e-03, 8.1498e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9857563B2/embodiment-3")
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
