"""US8314999B1/embodiment-4: miniature camera lens, 4 elements, 3.61 mm, f/2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.61 / 2.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.085, None),  # 1: stop
    (1.56085, 0.513, (1.544, 55.9)),
    (28.4191, 0.08, None),
    (9.6712, 0.481, (1.65, 21.4)),
    (3.2148, 0.794, None),  # 5
    (3.1737, 0.478, (1.544, 55.9)),
    (1.61079, 0.197, None),
    (1.11669, 0.665, (1.544, 55.9)),
    (1.26775, 0.5, None),
    (INF, 0.3, (1.516, 64.1)),  # 10
    (INF, 0.189, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-5.9004, 1.41028e-01, -1.65254e-01, 3.08541e-02, -2.67153e-01, 3.29279e-01, 2.70187e-01, -7.74465e-01),
    3: (-1.0, -3.16333e-01, 2.18718e-01, -3.06591e-02, -1.38777e-01, 9.21151e-02, 1.70624e-01, -4.90971e-01),
    4: (-1.0, -2.52174e-01, 3.39679e-01, -5.027e-02, 1.99421e-01, -1.74248e-01, -3.2289e-01, 2.26114e-01),
    5: (1.33529, -2.56802e-02, 1.76501e-01, -5.48387e-02, 4.50207e-02, 4.44982e-02, 7.01662e-02, -1.63805e-01),
    6: (3.39999, -7.09362e-02, -4.52782e-02, 4.0448e-02, -2.92674e-02, 0.0, 0.0, 0.0),
    7: (-16.7675, -6.18803e-02, 4.49273e-02, -3.24982e-02, 8.01995e-05, 3.72155e-03, -8.11925e-04, 0.0),
    8: (-0.769257, -5.96583e-01, 5.01473e-01, -3.40382e-01, 1.24855e-01, -1.99571e-02, 7.41554e-04, 0.0),
    9: (-1.2145, -3.34871e-01, 2.32705e-01, -1.14976e-01, 3.08459e-02, -3.92909e-03, 1.72329e-04, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8314999B1/embodiment-4")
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
