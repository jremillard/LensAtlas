"""US10768394B2/embodiment-7: miniature camera lens, 4 elements, 1.24 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 400.0
STOP = 3
EPD = 1.24 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (-0.516, 0.122, (1.536, 56.1)),  # 1
    (-0.545, -0.043, None),
    (INF, 0.222, None),  # 3: stop
    (37.61, 0.326, (1.535, 56)),
    (-38.608, 0.247, None),  # 5
    (1.212, 0.761, (1.535, 56)),
    (-0.495, 0.291, None),
    (-0.265, 0.45, (1.634, 20.4)),
    (-0.473, 0.332, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-1.3761, 6.5989e-01, -6.437e+00, 1.4955e+02, -1.0531e+03, 0.0, 0.0, 0.0),
    2: (1.6592, 2.7647e+00, 6.8964e+00, 9.6189e+01, 4.654e+02, 0.0, 0.0, 0.0),
    4: (-99.0, -1.6249e+00, -8.8115e+00, 1.3752e+02, -1.4706e+03, 5.0724e+03, 0.0, 0.0),
    5: (99.0, -2.6771e+00, 3.8759e+00, -5.7846e+01, 4.7604e+02, -2.0102e+03, 3.1394e+03, 0.0),
    6: (-2.8533, -9.0858e-01, -2.2636e+00, 1.6018e+01, -1.3028e+02, 3.7396e+02, -3.2618e+02, 0.0),
    7: (-0.93807, 1.4421e+00, -5.6041e+00, 1.13e+01, -1.6558e+01, 1.251e+01, -9.3235e-02, 0.0),
    8: (-2.0089, -5.2268e-02, -2.5868e+00, 1.2805e+01, -2.1913e+01, 1.7169e+01, -5.1966e+00, 0.0),
    9: (-2.0885, 6.5638e-02, -1.0486e+00, 2.5689e+00, -1.4661e+00, -2.5967e+00, 4.0194e+00, -1.5646e+00),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10768394B2/embodiment-7")
    lens.surfaces.add(index=0, thickness=distance)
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


lens = build(ROWS, EPD, distance=OBJECT_DISTANCE)
out = {"f": value(lens.paraxial.f2())}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
