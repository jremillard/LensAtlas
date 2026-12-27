"""US12571995B2/embodiment-11: miniature camera lens, 4 elements, 8.61 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 8.61 / 2.05

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -1.016, None),  # 1: stop
    (2.5572, 1.74, (1.545, 56.1)),
    (-6.267, 0.06, None),
    (6.6955, 0.411, (1.614, 25.6)),
    (1.85, 1.0, None),  # 5
    (INF, 0.1, (1.517, 64.2)),
    (INF, 1.534, None),
    (INF, 0.527, None),
    (-8.1587, 0.622, (1.686, 18.4)),
    (-4.9749, 0.032, None),  # 10
    (-4.2307, 0.33, (1.544, 56)),
    (-22.1953, 0.492, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.94, None),
]

ASPHERES = {  # surface: K, A1, A2, ... A20
    1: (0.0, -6.995793e-05, -9.617386e-04, 1.560573e-04, 1.321483e-03, -1.829376e-03, 1.153006e-03, -5.355816e-04, 2.007424e-04, -5.130121e-05, 6.439034e-06, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    2: (-4.827283, 0.0, 0.0, 0.0, 3.5251024e-02, 0.0, -6.78949694e-03, 0.0, 1.64367185e-03, 0.0, -2.40218423e-04, 0.0, 1.66899294e-05, 0.0, -2.96813217e-07, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (-14.44012, 0.0, 0.0, 0.0, 3.55385205e-03, 0.0, -1.32612828e-05, 0.0, 4.78684635e-04, 0.0, -3.37133992e-04, 0.0, 8.42440575e-05, 0.0, -7.34014649e-06, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (5.480658, 0.0, 0.0, 0.0, -7.24137494e-02, 0.0, 3.21869933e-02, 0.0, -7.19120725e-03, 0.0, 2.54164144e-04, 0.0, 2.59090775e-04, 0.0, -4.08803611e-05, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (-7.062648, 0.0, 0.0, 0.0, 4.06007344e-02, 0.0, -5.07536103e-02, 0.0, 6.23952212e-02, 0.0, -3.91043729e-02, 0.0, 1.34119123e-02, 0.0, -1.84289978e-03, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (-13.16745, 0.0, 0.0, 0.0, -9.22991357e-02, 0.0, 1.52611941e-01, 0.0, -4.52698538e-01, 0.0, 7.74339054e-01, 0.0, -8.31780968e-01, 0.0, 5.60231917e-01, 0.0, -2.27570879e-01, 0.0, 5.02161382e-02, 0.0, -4.53662144e-03),
    10: (2.346047, 0.0, 0.0, 0.0, -2.71744213e-01, 0.0, 7.35950641e-01, 0.0, -1.2993518e+00, 0.0, 1.38944957e+00, 0.0, -9.42161701e-01, 0.0, 4.07855773e-01, 0.0, -1.08856976e-01, 0.0, 1.61281967e-02, 0.0, -9.90719176e-04),
    11: (4.79861, 0.0, 0.0, 0.0, -2.76512584e-01, 0.0, 9.03636164e-01, 0.0, -1.60635514e+00, 0.0, 1.72965158e+00, 0.0, -1.19222448e+00, 0.0, 5.32559369e-01, 0.0, -1.49706384e-01, 0.0, 2.40494707e-02, 0.0, -1.67392674e-03),
    12: (25.61551, 0.0, 0.0, 0.0, -8.64642741e-03, 0.0, -3.22885328e-03, 0.0, -3.82288349e-03, 0.0, -6.68384215e-04, 0.0, 3.71802041e-03, 0.0, -2.60561066e-03, 0.0, 8.58241028e-04, 0.0, -1.4270437e-04, 0.0, 9.75576397e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 9, 4: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12571995B2/embodiment-11")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        number = first + i - 1  # in the lens
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [*terms],  # starts with r^1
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
