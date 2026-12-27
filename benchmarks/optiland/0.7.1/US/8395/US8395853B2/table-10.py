"""US8395853B2/table-10: miniature camera lens, 5 elements, 2.91 mm, f/2.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.91 / 2.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (4.079129, 1.047, (1.544, 55.9)),  # 1
    (1.334109, 3.382, None),
    (INF, 0.128, None),  # 3: stop
    (48.069221, 0.735, (1.53, 55.8)),
    (-4.151257, 0.42, None),  # 5
    (4.21458, 3.196, (1.729, 54.5)),
    (-3.48806, 0.112, None),
    (-3.859727, 0.401, (1.847, 23.8)),
    (4.649684, 0.483, None),
    (2.564791, 0.958, (1.53, 55.8)),  # 10
    (64.50927, 1.2, None),
    (INF, 0.3, (1.516, 64.1)),
    (INF, 0.3, None),
    (INF, 0.4, (1.516, 64.1)),
    (INF, 0.402, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-4.68209, 8.93399e-03, -1.53209e-03, 9.62717e-05, -3.6777e-06, 0.0),
    2: (-2.15316, 1.02117e-01, -2.12956e-02, 8.2118e-03, -1.75543e-03, 6.19459e-05),
    4: (0.0, 5.26464e-03, 1.52809e-03, -2.35704e-03, 1.59802e-04, 0.0),
    5: (-6.07386, -1.00716e-02, 5.40596e-04, -1.6703e-03, 1.57886e-04, 0.0),
    6: (-0.80105, -1.91955e-03, -8.34906e-04, -1.65457e-04, 0.0, 0.0),
    7: (-0.00253538, 1.45083e-04, 2.76626e-04, -4.65162e-04, 7.3612e-05, 0.0),
    8: (0.0199546, 8.8011e-04, -9.02972e-04, 3.17479e-04, -9.35615e-06, 0.0),
    9: (0.0, -6.07285e-03, 1.19402e-03, -2.98351e-04, 1.00341e-04, 0.0),
    10: (-7.38713, 2.33066e-02, -3.41982e-03, 5.34943e-04, -5.71907e-05, 0.0),
    11: (-1.0, 5.22521e-03, 7.22062e-03, -1.19653e-03, 4.26826e-05, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8395853B2/table-10")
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
