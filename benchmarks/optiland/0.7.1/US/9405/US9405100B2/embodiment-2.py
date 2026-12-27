"""US9405100B2/embodiment-2: miniature camera lens, 6 elements, 3.64 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.64 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.153, 0.458, (1.572, 58.7)),  # 1
    (335.57, 0.012, None),
    (INF, 0.016, None),  # 3: stop
    (2.155, 0.24, (1.634, 23.8)),
    (1.418, 0.337, None),  # 5
    (5.467, 0.329, (1.544, 55.9)),
    (3.508, 0.105, None),
    (10.749, 0.491, (1.544, 55.9)),
    (-1.949, 0.3, None),
    (-0.76, 0.285, (1.634, 23.8)),  # 10
    (-1.214, 0.084, None),
    (1.725, 1.268, (1.535, 56.3)),
    (1.736, 0.5, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.395, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.24457, -3.5922e-03, 3.8748e-02, -7.2214e-02, 4.6314e-03, 9.9599e-02, -7.7512e-02, 0.0),
    2: (-20.0, -3.0418e-02, 1.2918e-01, -1.6441e-01, 2.8122e-02, 4.2875e-02, -3.6527e-02, 0.0),
    4: (-13.449, -2.7734e-02, 6.5777e-02, -1.2333e-02, -1.4011e-01, 4.4865e-02, 1.5158e-02, 0.0),
    5: (-4.3098, -2.1105e-02, 3.872e-02, 7.6934e-02, -2.2788e-01, 1.5329e-01, -2.4257e-02, 0.0),
    6: (-14.316, -7.559e-02, -4.3505e-02, 3.662e-02, 1.3003e-02, -5.907e-11, 0.0, 0.0),
    7: (-10.637, -7.4219e-02, 4.1101e-02, -8.3615e-02, 1.1203e-02, 1.5762e-03, 0.0, 0.0),
    8: (-20.0, -8.1612e-02, 3.7678e-02, 2.9213e-02, -7.4599e-02, -4.2027e-02, 1.1763e-01, -4.847e-02),
    9: (1.0656, -2.9725e-02, -1.3289e-03, 2.3233e-02, 3.7969e-02, 1.7118e-03, -6.082e-03, 0.0),
    10: (-3.7586, -4.8386e-02, -2.1777e-02, 1.2848e-01, -5.0342e-02, -1.2548e-02, 4.0294e-03, 1.3739e-03),
    11: (-0.84885, 1.3364e-01, -2.9464e-02, 1.5336e-02, 7.8336e-03, -3.0509e-03, -2.466e-03, 7.9323e-04),
    12: (-20.0, -1.2827e-01, 7.0279e-02, -4.1651e-02, 2.0986e-02, -5.9073e-03, 8.2073e-04, -4.436e-05),
    13: (-6.7333, -4.993e-02, 2.0733e-02, -8.2814e-03, 2.2581e-03, -3.8625e-04, 3.6257e-05, -1.3893e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9405100B2/embodiment-2")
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
