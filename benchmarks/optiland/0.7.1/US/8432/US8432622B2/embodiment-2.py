"""US8432622B2/embodiment-2: wide-angle lens, 4 elements, 1.6 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 1.6 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (53.4088, 0.81, (1.535, 56.3)),  # 1
    (2.62653, 3.001, None),
    (INF, 0.15, None),  # 3: stop
    (-88.4956, 1.759, (1.535, 56.3)),
    (-0.71911, 0.245, None),  # 5
    (-1.28593, 0.5, (1.634, 23.8)),
    (2.0, 0.25, None),
    (3.6781, 1.955, (1.535, 56.3)),
    (-1.40676, 1.0, None),
    (INF, 0.3, (1.517, 64.2)),  # 10
    (INF, 0.797, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-1.0, 9.34284e-03, -3.02372e-04, -9.5849e-06, 5.27934e-07),
    2: (-0.323781, 1.13114e-02, 2.24676e-03, 1.37541e-03, -3.27401e-04),
    4: (-1.0, -1.08142e-01, 1.32154e-01, -4.03721e-01, 3.89123e-01),
    5: (-2.76318, -9.85588e-02, 4.12297e-02, -2.88901e-02, 8.25254e-03),
    6: (-9.93925, -3.39251e-02, 7.61049e-03, 6.44023e-03, -1.55617e-03),
    7: (-10.9143, -9.94384e-03, 2.55485e-03, -6.49253e-04, 3.61939e-05),
    8: (-2.99545, -1.15893e-03, 1.32106e-04, 2.02523e-04, -5.19147e-06),
    9: (-1.42583, 1.31477e-02, -2.80051e-03, 9.9425e-04, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8432622B2/embodiment-2")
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
