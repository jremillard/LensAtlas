"""US12210139B2/embodiment-2: wide-angle lens, 9 elements, 6.32 mm, f/1.64. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 6.32 / 1.64

ROWS = [  # radius, thickness, (index, Abbe number)
    (200.0, 0.85, (1.806, 40.7)),  # 1
    (7.1677, 1.82, None),
    (-42.8162, 2.35, (1.923, 18.9)),
    (-16.5684, -0.08, None),
    (INF, 0.57, None),  # 5: stop
    (-7.2972, 2.47, (1.603, 38)),
    (-26.6754, 0.1, None),
    (-38.7315, 2.55, (1.618, 63.4)),
    (-8.2035, 0.05, None),
    (16.1985, 4.5, (1.693, 53.2)),  # 10
    (-10.8773, 0.1, None),
    (25.9554, 3.56, (1.804, 46.6)),
    (-10.3359, 0.005, (1.514, 38.8)),
    (-10.3359, 0.8, (1.847, 23.8)),
    (8.7044, 1.418, None),  # 15
    (INF, 0.902, None),
    (10.7647, 5.21, (1.62, 60.4)),
    (46.9723, 0.9, None),
    (INF, 0.9, (1.517, 64.2)),
    (INF, 1.024, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (34.1416, 2.93159e-03, -2.15409e-04, 1.15875e-05, -3.57156e-07, 4.76082e-09),
    2: (-0.0543988, 4.36817e-03, -1.64784e-04, 1.20697e-05, -2.4883e-07, 3.43113e-08),
    10: (0.259819, -1.50282e-04, 2.16338e-06, -4.52765e-08, 1.46568e-09, -4.88155e-12),
    11: (0.000278237, 1.60479e-04, 9.3743e-07, 2.08952e-08, -5.24604e-10, 2.15245e-11),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12, 8: 14, 9: 17}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12210139B2/embodiment-2")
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
