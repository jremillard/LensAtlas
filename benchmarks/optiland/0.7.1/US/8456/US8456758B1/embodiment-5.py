"""US8456758B1/embodiment-5: miniature camera lens, 5 elements, 3.75 mm, f/2.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.75 / 2.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.102, None),  # 1: stop
    (1.93201, 0.615, (1.535, 56.3)),
    (-5.2427, 0.159, None),
    (-3.4557, 0.258, (1.65, 21.4)),
    (-14.9925, 0.399, None),  # 5
    (-1.74007, 0.271, (1.535, 56.3)),
    (-1.32016, 0.174, None),
    (-1.60003, 0.706, (1.535, 56.3)),
    (-1.26009, 0.087, None),
    (3.4022, 0.78, (1.53, 55.8)),  # 10
    (1.05118, 0.7, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.443, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-2.39094, 1.34523e-03, -7.57016e-02, 3.87888e-02, -1.64485e-01, 0.0, 0.0, 0.0),
    3: (-37.5042, -1.48379e-01, -7.33273e-02, 7.93494e-02, -8.93457e-02, 0.0, 0.0, 0.0),
    4: (-6.89186, 2.0783e-03, 3.20407e-02, 3.11904e-02, 0.0, 0.0, 0.0, 0.0),
    5: (-31.7808, 7.88374e-02, 5.56152e-02, -9.34118e-04, 0.0, 0.0, 0.0, 0.0),
    6: (0.961018, -7.55694e-02, 1.06426e-01, 1.72349e-01, -5.7534e-02, 0.0, 0.0, 0.0),
    7: (-1.57721, 1.25435e-02, 5.43574e-02, 1.07427e-02, 2.05248e-02, 0.0, 0.0, 0.0),
    8: (0.560463, 3.02684e-01, -1.83743e-01, 1.14429e-01, -5.20961e-02, 1.69204e-02, 0.0, 0.0),
    9: (-1.09862, 7.2842e-02, -3.22849e-03, 5.65453e-03, -9.67698e-03, 8.076e-03, -2.73625e-03, 2.35647e-04),
    10: (-63.1444, -1.28932e-01, 6.30537e-02, -1.38153e-02, 1.63678e-03, -1.00315e-04, 5.96721e-07, 0.0),
    11: (-5.35693, -6.17981e-02, 2.21665e-02, -5.15511e-03, 6.94174e-04, -4.85476e-05, 1.31354e-06, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8456758B1/embodiment-5")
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
