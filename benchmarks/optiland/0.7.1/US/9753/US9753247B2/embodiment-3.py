"""US9753247B2/embodiment-3: miniature camera lens, 4 elements, 3.4 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.4 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.052, None),  # 1: stop
    (2.066, 0.524, (1.535, 55.7)),
    (-3.647, 0.535, None),
    (-0.92, 0.358, (1.65, 21.4)),
    (-1.628, 0.536, None),  # 5
    (1.713, 0.699, (1.535, 55.7)),
    (18.822, 0.191, None),
    (-10.148, 0.539, (1.535, 55.7)),
    (2.533, 0.45, None),
    (INF, 0.353, (1.517, 64.2)),  # 10
    (INF, 0.189, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-2.9561, -7.4601e-02, -2.1734e-01, 1.1927e-01, -7.0874e-01, 0.0, 0.0, 0.0),
    3: (10.681, -2.1818e-01, -9.9711e-02, 2.3289e-02, -1.3242e-01, 0.0, 0.0, 0.0),
    4: (-2.3458, -3.5538e-01, 4.1267e-01, 1.7338e+00, -1.876e+00, -4.4144e+00, 9.5114e+00, -5.0148e+00),
    5: (-0.16533, -9.548e-02, 3.8957e-01, 1.8543e-01, -4.6752e-02, -2.2935e-01, -1.1063e-01, 2.0142e-01),
    6: (-7.5501, -2.0742e-02, 1.2101e-02, -2.3806e-03, -8.065e-04, 1.3954e-04, 1.2182e-04, -2.8495e-05),
    7: (47.979, -4.8452e-03, -1.1735e-03, 6.5865e-04, 6.9302e-06, -1.3555e-05, -1.1356e-05, -2.9766e-07),
    8: (10.839, -1.9736e-02, 1.3789e-02, 6.122e-04, -2.5615e-04, -9.171e-05, -1.3566e-05, 5.9053e-06),
    9: (0.3473, -8.6032e-02, 1.4221e-02, -2.6266e-04, -3.9698e-04, 2.2105e-05, 1.3823e-05, -2.8501e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9753247B2/embodiment-3")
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
