"""US9823449B1/embodiment-4: miniature camera lens, 5 elements, 6.49 mm, f/2.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 6.49 / 2.65

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.58, 1.09, (1.535, 56)),  # 1
    (-4.72, 0.06, None),
    (-4.95, 0.24, (1.609, 26)),
    (2.97, 0.21, None),
    (INF, 0.89, None),  # 5: stop
    (7.54, 0.25, (1.535, 56)),
    (4.44, 1.0, None),
    (-3.37, 0.4, (1.545, 56)),
    (-10.02, 0.05, None),
    (-50.11, 0.66, (1.643, 22)),  # 10
    (-9.02, 0.3, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.61, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.48295, 1.6497e-02, 5.4238e-03, 2.6117e-03, -2.5816e-04, 4.2825e-04, 1.3094e-04, 0.0),
    2: (7.0386, 9.0404e-02, -4.2379e-02, 3.188e-02, -1.5014e-02, 3.4597e-03, 0.0, 0.0),
    3: (-5.7548, 3.8634e-02, 1.633e-02, -1.3584e-02, 5.3068e-03, 2.5183e-04, 0.0, 0.0),
    4: (-10.0, 4.1979e-02, 4.9234e-02, 6.5098e-02, -1.2075e-01, 1.0187e-01, 7.0959e-03, 0.0),
    6: (-45.294, -2.0157e-01, 7.6486e-02, -3.713e-02, 5.5969e-02, 2.5086e-02, -3.0628e-02, 0.0),
    7: (-21.992, -1.5505e-01, 9.1722e-02, -6.8924e-02, 1.169e-01, -6.4292e-02, 1.4302e-02, 0.0),
    8: (2.8645, 3.3912e-02, -1.357e-01, 9.8156e-02, -3.2335e-02, 7.4846e-04, 1.6483e-03, 0.0),
    9: (30.451, 7.1367e-02, -1.1075e-01, 7.0262e-02, -3.098e-02, 7.9217e-03, -1.0093e-03, 4.2021e-05),
    10: (-30.0, -3.2413e-02, 3.0347e-02, -2.0526e-02, 6.0836e-03, -7.7994e-04, 3.6759e-05, 0.0),
    11: (-20.0, -6.5544e-02, 2.2633e-02, -3.9317e-03, -3.1669e-04, 2.9277e-04, -5.6791e-05, 4.4689e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9823449B1/embodiment-4")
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
