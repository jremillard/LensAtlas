"""US10306031B2/embodiment-3: miniature camera lens, 4 elements, 8.93 mm, f/2.71. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 8.93 / 2.71

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.573, None),  # 1: stop
    (2.333, 1.746, (1.497, 81.3)),
    (45.014, 0.282, None),
    (200.0, 0.35, (1.642, 22.5)),
    (4.364, 0.682, None),  # 5
    (-228.153, 0.756, (1.639, 23.5)),
    (-2.821, 0.2, None),
    (-1.117, 0.422, (1.614, 26)),
    (-2.043, 3.8, None),
    (INF, 0.21, (1.617, 64.2)),  # 10
    (INF, 0.403, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.40757, -7.3272e-04, 2.0606e-03, -2.814e-03, 9.91e-04, -2.0853e-04, 0.0, 0.0),
    3: (90.0, 4.9484e-02, -3.9739e-02, -8.9969e-03, 1.2248e-02, -3.6259e-03, 3.7141e-04, 0.0),
    4: (-90.0, 1.7161e-01, -1.5337e-01, 9.3862e-02, -4.6353e-02, 1.485e-02, -1.7696e-03, 0.0),
    5: (10.006, 1.1922e-01, -1.0576e-01, 2.6762e-02, 3.7538e-02, -3.9876e-02, 1.1995e-02, 0.0),
    6: (-90.0, -6.4318e-02, -1.3826e-02, -6.3272e-02, 7.6501e-02, -5.3732e-02, 1.4729e-02, 0.0),
    7: (2.1907, -5.0907e-02, 2.8708e-02, -6.637e-02, 6.9334e-02, -3.3311e-02, 7.0141e-03, 0.0),
    8: (-0.51087, 1.3009e-01, 4.1305e-02, -1.0991e-01, 1.1031e-01, -5.8855e-02, 1.801e-02, -2.2589e-03),
    9: (0.22842, 9.8594e-02, 1.0112e-02, -4.2466e-02, 3.2384e-02, -1.4593e-02, 3.8247e-03, -4.2467e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10306031B2/embodiment-3")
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
