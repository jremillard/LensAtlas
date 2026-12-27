"""US9448385B2/embodiment-1: miniature camera lens, 6 elements, 4.19 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.19 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.35, None),  # 1: stop
    (1.676, 0.604, (1.565, 54.5)),
    (7.221, 0.06, None),
    (56.882, 0.23, (1.65, 21.4)),
    (6.852, 0.454, None),  # 5
    (13.806, 0.351, (1.65, 21.4)),
    (12.43, 0.25, None),
    (-3.703, 0.852, (1.565, 54.5)),
    (-1.673, 0.05, None),
    (2.823, 0.32, (1.65, 21.4)),  # 10
    (1.907, 0.671, None),
    (3.398, 0.424, (1.535, 55.7)),
    (1.561, 0.3, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.454, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.18236, -7.3168e-03, 3.4749e-02, -9.0661e-02, 1.0269e-01, -5.1432e-02, 1.5926e-03, 0.0),
    3: (3.0, -4.708e-02, -6.5871e-02, 2.7827e-01, -3.5974e-01, 1.9713e-01, -4.2918e-02, 0.0),
    4: (3.0, -4.5682e-02, -2.3608e-03, 3.0479e-01, -4.844e-01, 3.267e-01, -7.5873e-02, 0.0),
    5: (-7.9614, 1.4728e-03, 4.1007e-02, 9.1522e-02, -1.5332e-01, 7.1663e-02, 1.9541e-02, 0.0),
    6: (-20.0, -1.6934e-01, 2.4013e-01, -1.0396e+00, 2.1704e+00, -2.6066e+00, 1.6238e+00, -3.9106e-01),
    7: (-20.0, -1.2375e-01, 1.3285e-01, -3.728e-01, 5.3947e-01, -4.5269e-01, 2.0672e-01, -3.6434e-02),
    8: (-16.564, -3.0502e-02, 5.2468e-02, -3.713e-02, 1.6045e-02, -2.7334e-03, 0.0, 0.0),
    9: (-1.7368, 1.251e-02, -1.097e-02, 2.0197e-03, 1.8476e-02, -1.3541e-02, 3.6612e-03, -3.6262e-04),
    10: (-1.7312, -1.0421e-01, 2.5362e-02, -8.9906e-03, 1.1884e-03, -4.7946e-05, 0.0, 0.0),
    11: (-7.7362, -5.1493e-02, 2.3601e-03, 3.8807e-03, -3.3247e-03, 1.1219e-03, -1.6849e-04, 9.5275e-06),
    12: (-6.2967, -2.2509e-01, 9.0299e-02, -2.3754e-02, 4.8664e-03, -6.9413e-04, 5.763e-05, -2.0662e-06),
    13: (-6.1093, -1.146e-01, 4.6501e-02, -1.6185e-02, 4.0635e-03, -6.2355e-04, 5.0934e-05, -1.6907e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9448385B2/embodiment-1")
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
