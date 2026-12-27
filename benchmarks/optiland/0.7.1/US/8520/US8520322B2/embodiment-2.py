"""US8520322B2/embodiment-2: camera lens, 5 elements, 17.15 mm, f/5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 17.15 / 5

ROWS = [  # radius, thickness, (index, Abbe number)
    (7.1422, 2.6, (1.583, 30.2)),  # 1
    (5.3471, 1.073, None),
    (39.4215, 0.826, (1.514, 56.8)),
    (-91.9776, 0.397, None),
    (INF, 0.17, None),  # 5: stop
    (35.652, 3.06, (1.772, 49.6)),
    (-4.507, 0.01, None),
    (-4.506, 2.29, (1.847, 23.8)),
    (-7.53, 3.17, None),
    (-4.954, 0.9, (1.487, 70.4)),  # 10
    (-37.909, 5.0, None),
    (INF, 0.7, (1.516, 64.1)),
    (INF, 2.608, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.169735, 1.25065e-04, 6.57459e-06, -6.10771e-08, 0.0),
    2: (1.7746, 9.82257e-05, 8.14013e-05, -9.82062e-06, 1.92912e-06),
    3: (7.35998, -2.57259e-03, -1.36673e-04, 5.21075e-06, -3.09192e-06),
    4: (-90.0, -3.7694e-03, -1.69435e-04, -1.41713e-05, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8520322B2/embodiment-2")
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
