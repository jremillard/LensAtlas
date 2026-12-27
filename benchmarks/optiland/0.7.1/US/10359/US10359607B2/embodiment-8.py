"""US10359607B2/embodiment-8: camera lens, 5 elements, 4.58 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 4.58 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (5.237, 0.6, (1.804, 46.5)),  # 1
    (3.0, 1.268, None),
    (4.609, 2.256, (1.806, 40.9)),
    (-19.054, 0.076, None),
    (INF, 0.292, None),  # 5: stop
    (14.561, 0.43, (1.66, 20.4)),
    (2.659, 0.087, None),
    (3.662, 1.956, (1.544, 56)),
    (-2.286, 1.4, None),
    (5.246, 0.643, (1.544, 56)),  # 10
    (1.623, 0.6, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.462, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    6: (45.741, -8.5953e-02, 1.5251e-01, -3.3294e-01, 4.2778e-01, -3.0832e-01, 9.5268e-02, 0.0),
    7: (-5.6043, -1.0238e-01, 1.7927e-01, -2.1364e-01, 1.5226e-01, -6.1433e-02, 1.0536e-02, 0.0),
    8: (-37.269, 9.5201e-03, 3.1717e-02, -2.9169e-02, 1.4321e-02, -4.0588e-03, 5.6725e-04, -2.8248e-05),
    9: (-1.4935, -1.497e-02, 1.4631e-02, -1.8036e-02, 1.5214e-02, -6.9992e-03, 1.7339e-03, -1.712e-04),
    10: (-89.38, -7.6399e-02, 6.8066e-03, 1.217e-03, 6.9073e-05, -2.3745e-04, 5.3795e-05, -3.5458e-06),
    11: (-5.7809, -3.5193e-02, 6.4399e-03, -7.3951e-04, 3.5207e-05, 3.588e-07, -1.1873e-07, 5.5059e-09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10359607B2/embodiment-8")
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
