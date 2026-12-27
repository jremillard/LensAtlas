"""US9952410B2/embodiment-1: miniature camera lens, 6 elements, 1.3 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 1.3 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (9.372, 0.771, (1.535, 55.8)),  # 1
    (2.532, 2.006, None),
    (-1.599, 1.048, (1.544, 56)),
    (-2.178, 0.665, None),
    (INF, 0.057, None),  # 5: stop
    (2.346, 0.633, (1.535, 55.8)),
    (-1.438, 0.219, None),
    (-1.978, 0.942, (1.535, 55.8)),
    (-0.672, 0.165, None),
    (-0.52, 0.3, (1.639, 23.5)),  # 10
    (-4.119, 0.05, None),
    (-5.692, 1.139, (1.544, 56)),
    (-0.791, 0.05, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.65, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-1.1333, 1.0707e-03, -6.3694e-05, 0.0, 0.0, 0.0, 0.0),
    2: (0.45695, -5.3021e-03, 2.6378e-03, 0.0, 0.0, 0.0, 0.0),
    3: (-0.89258, 4.602e-02, 3.8413e-03, -2.774e-03, 1.2395e-04, 0.0, 0.0),
    4: (-1.6234, 8.6146e-02, -2.9275e-02, 4.2555e-02, -1.9429e-02, 0.0, 0.0),
    6: (-19.949, 2.5133e-01, -5.6453e-01, 1.7357e+00, -4.897e+00, 4.2472e+00, 0.0),
    7: (-4.4921, 6.242e-02, -6.7775e-01, 1.6569e+00, -3.5854e+00, 2.3244e+00, 0.0),
    8: (-5.7012, 1.6563e-01, -5.7413e-01, -4.2888e-02, -2.6358e-02, 0.0, 0.0),
    9: (-1.6815, 4.1948e-01, -4.6713e-01, -5.6339e-01, 1.2353e+00, -6.0106e-01, 0.0),
    10: (-1.1763, 4.8429e-01, -4.2238e-01, 2.8142e-01, -1.1807e-01, 0.0, 0.0),
    11: (3.4876, -2.1619e-01, 6.4159e-01, -4.8961e-01, 1.4476e-01, -1.145e-02, 0.0),
    12: (4.1727, 1.5376e-01, 2.6768e-02, -4.7176e-02, 1.3688e-02, 1.3112e-03, -8.2218e-04),
    13: (-1.8571, 1.4973e-01, 9.732e-02, -2.396e-01, 1.8413e-01, -5.6926e-02, 5.9674e-03),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9952410B2/embodiment-1")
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
