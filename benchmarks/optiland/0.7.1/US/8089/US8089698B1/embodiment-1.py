"""US8089698B1/embodiment-1: wide-angle lens, 4 elements, 0.81 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 0.81 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (25.4086, 2.013, (1.532, 56)),  # 1
    (0.67603, 1.255, None),
    (1.63674, 2.2, (1.632, 23)),
    (7.5566, 0.18, None),
    (INF, 0.1, None),  # 5: stop
    (5.6678, 1.1, (1.512, 57)),
    (-1.96228, 0.119, None),
    (3.499, 0.875, (1.512, 57)),
    (-1.69859, 0.346, None),
    (INF, 0.7, (1.517, 64.2)),  # 10
    (INF, 0.357, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (11.6699, -7.86024e-04, 1.01292e-05, -2.17169e-08, -1.35954e-09),
    2: (-0.915435, -2.25124e-02, -1.18595e-02, 5.53539e-04, -4.51931e-04),
    3: (-0.759798, 5.54495e-03, -1.32088e-03, 1.11459e-03, 2.81119e-06),
    4: (83.0401, 5.72479e-02, -2.84834e-02, -1.38442e-02, 0.0),
    6: (0.0, -3.2069e-02, 3.86244e-02, -4.79236e-02, 0.0),
    7: (-0.784868, -2.31457e-02, -1.77835e-01, 1.33159e-01, -4.15319e-02),
    8: (0.0, -5.37562e-02, -2.19068e-02, -2.43482e-03, -2.38678e-03),
    9: (0.0, 1.03804e-01, 1.47059e-02, -3.17488e-02, 8.13593e-03),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8089698B1/embodiment-1")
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
