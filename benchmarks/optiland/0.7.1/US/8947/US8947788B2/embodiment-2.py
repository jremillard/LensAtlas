"""US8947788B2/embodiment-2: miniature camera lens, 7 elements, 4.34 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.34 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (5.0004, 0.267, (1.64, 23.3)),  # 1
    (3.2863, 0.262, None),
    (INF, -0.212, None),  # 3: stop
    (2.08568, 0.605, (1.544, 55.9)),
    (24.1896, 0.225, None),  # 5
    (2.338, 0.27, (1.64, 23.3)),
    (1.85379, 0.43, None),
    (10.3702, 0.669, (1.544, 55.9)),
    (-4.2396, 0.343, None),
    (-1.12395, 0.312, (1.64, 23.3)),  # 10
    (-1.79723, 0.05, None),
    (6.692, 0.591, (1.535, 56.3)),
    (-1.74302, 0.208, None),
    (-8.5712, 0.87, (1.535, 56.3)),
    (1.61474, 0.7, None),  # 15
    (INF, 0.2, (1.516, 64.1)),
    (INF, 0.312, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-18.8822, -2.05662e-02, 3.33322e-03, -6.92096e-04, 1.46409e-03, -3.52848e-04, 0.0),
    2: (-19.9587, -3.06678e-02, 1.54661e-02, -7.82046e-03, 5.58844e-03, -1.19318e-03, 0.0),
    4: (-3.39052, -1.19377e-02, 6.25126e-02, -5.6864e-02, 2.94485e-02, -5.33189e-03, -1.19682e-03),
    5: (-1.0, -2.19227e-02, 2.52136e-02, -8.03234e-03, -2.66862e-02, 2.45491e-02, -7.62808e-03),
    6: (-3.38341, -1.18247e-01, 7.25706e-02, -6.5774e-02, 3.75162e-02, -1.74387e-02, 3.17469e-03),
    7: (-3.23623, -7.87347e-02, 4.92939e-02, -2.91904e-02, 1.00812e-02, -3.33547e-03, 5.16458e-04),
    8: (-1.0, -2.63338e-02, -1.03501e-02, 6.93688e-03, -3.52315e-03, -8.44741e-04, 4.91546e-04),
    9: (-0.320247, -2.11376e-02, -2.0743e-02, 3.79361e-03, -2.4699e-04, 1.5071e-04, 1.92558e-04),
    10: (-1.69142, 1.27414e-01, -1.46717e-01, 9.27011e-02, -3.75321e-02, 1.17194e-02, -1.81681e-03),
    11: (-1.28637, 4.3841e-02, -4.33653e-02, 2.70102e-02, -9.9971e-03, 2.52409e-03, -2.76705e-04),
    12: (-1.0, -8.75369e-02, 2.92389e-02, -7.75804e-03, 7.24668e-04, 4.83313e-05, -5.83671e-06),
    13: (-7.19242, -1.5892e-02, -2.36127e-03, 8.86321e-03, -3.32322e-03, 5.24353e-04, -3.1862e-05),
    14: (-18.9184, -4.40176e-02, 8.86032e-03, -4.08014e-04, 3.70251e-06, 7.68168e-07, -3.39695e-07),
    15: (-7.67113, -2.15024e-02, 3.48346e-03, -5.16814e-04, 4.4865e-05, -3.00049e-06, 1.0943e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8947788B2/embodiment-2")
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
