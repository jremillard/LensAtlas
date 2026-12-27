"""US9823445B2/embodiment-5: miniature camera lens, 7 elements, 1.08 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 1.08 / 1.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (12.98, 1.05, (1.589, 61.3)),  # 1
    (2.996, 1.912, None),
    (-23.584, 0.65, (1.544, 55.9)),
    (1.578, 1.15, None),
    (-2.515, 0.65, (1.544, 55.9)),  # 5
    (-20.061, 0.05, None),
    (3.096, 1.58, (1.583, 30.2)),
    (-3.931, -0.05, None),
    (INF, 0.12, None),  # 9: stop
    (2.062, 0.954, (1.65, 21.5)),  # 10
    (0.709, 0.01, (1.514, 38.8)),
    (0.592, 2.247, (1.544, 55.9)),
    (-2.461, 0.8, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.2, None),  # 15
    (INF, 0.4, (1.517, 64.2)),
    (INF, 0.457, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (11.803, 2.3802e-03, 1.6617e-03, -2.0167e-04, 1.2094e-05, 0.0),
    4: (0.21732, -6.5399e-02, 5.7339e-03, -7.3204e-03, 2.0883e-03, 0.0),
    5: (-15.535, -2.5079e-01, 1.5608e-01, -4.8266e-02, 3.7221e-03, 0.0),
    6: (90.0, -5.8486e-02, 4.3632e-02, -2.0412e-02, 1.9071e-03, 0.0),
    7: (0.70051, 2.0236e-02, -3.1239e-02, 6.7073e-03, -2.2735e-03, 0.0),
    8: (-8.4256, -3.6017e-02, 3.5178e-02, -3.9444e-02, 1.5841e-02, 0.0),
    10: (-0.87038, -5.0231e-02, 5.2399e-02, -7.1202e-02, 5.1794e-02, -1.5447e-02),
    11: (-0.78615, -2.3087e-01, 4.1827e-01, -6.4824e-01, 4.8141e-01, -1.3515e-01),
    12: (-3.5314, 4.6334e-01, -3.4821e-02, -7.4039e-01, 8.4436e-01, -2.7438e-01),
    13: (-11.968, -5.4384e-02, 4.9935e-02, -2.5874e-02, 7.1057e-03, -9.9491e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 10, 7: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9823445B2/embodiment-5")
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
