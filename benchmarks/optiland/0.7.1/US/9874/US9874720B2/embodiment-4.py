"""US9874720B2/embodiment-4: miniature camera lens, 5 elements, 4.2 mm, f/2.02. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.2 / 2.02

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.417, None),  # 1: stop
    (1.419, 0.637, (1.544, 55.9)),
    (12.648, 0.042, None),
    (42.726, 0.231, (1.639, 23.5)),
    (3.787, 0.352, None),  # 5
    (-24.176, 0.422, (1.639, 23.5)),
    (-21.76, 0.478, None),
    (3.1, 0.3, (1.639, 23.5)),
    (2.583, 0.425, None),
    (2.19, 0.718, (1.535, 55.7)),  # 10
    (1.612, 0.4, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.423, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-3.9476, 1.5297e-01, 3.1489e-02, -2.1796e-01, 2.9932e-01, -1.4745e-01, 0.0, 0.0),
    3: (89.901, -2.1027e-01, 4.0102e-01, -3.1333e-01, 7.0404e-02, -5.833e-03, 0.0, 0.0),
    4: (-20.38, -2.465e-01, 6.6342e-01, -6.6259e-01, 3.2112e-01, -4.1919e-02, 0.0, 0.0),
    5: (-28.496, -2.2997e-02, 3.2066e-01, -3.32e-01, 1.0412e-01, 1.3084e-01, 0.0, 0.0),
    6: (34.515, -1.5694e-01, 9.573e-02, -3.193e-01, 7.3215e-01, -7.9272e-01, 3.6953e-01, 0.0),
    7: (53.708, -1.5089e-01, 1.3885e-01, -2.962e-01, 4.7549e-01, -3.7435e-01, 1.3433e-01, 0.0),
    8: (-89.984, 2.2868e-02, -1.4897e-01, 4.7563e-02, 3.0241e-02, -4.7233e-02, 1.4791e-02, 0.0),
    9: (-88.257, 5.5897e-03, -9.3236e-02, 6.8103e-02, -3.4918e-02, 1.0767e-02, -1.3291e-03, -6.6516e-06),
    10: (-29.545, -1.5191e-01, 2.6556e-02, 1.1409e-02, -5.0152e-03, 7.2775e-04, -3.9272e-05, 1.8507e-07),
    11: (-8.3226, -9.0796e-02, 3.3934e-02, -1.3919e-02, 4.1787e-03, -7.8191e-04, 7.962e-05, -3.2945e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9874720B2/embodiment-4")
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
