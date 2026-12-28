"""US12481131B2/embodiment-1: wide-angle lens, 8 elements, 4.05 mm, f/1.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 4.05 / 1.65

ROWS = [  # radius, thickness, (index, Abbe number)
    (23.35, 1.0, (1.583, 59.4)),  # 1
    (3.8, 2.808, None),
    (16.31, 1.182, (1.846, 17.9)),
    (30.8, 1.011, None),
    (-6.7, 3.908, (1.518, 63.5)),  # 5
    (-7.2, 0.189, None),
    (INF, -0.089, None),  # 7: stop
    (7.66, 2.782, (1.729, 54.7)),
    (-5.82, 0.005, (1.514, 38.8)),
    (-5.82, 0.6, (1.673, 32.1)),  # 10
    (10.62, 0.233, None),
    (6.02, 1.77, (1.729, 54.7)),
    (20.78, 1.392, None),
    (13.16, 1.634, (1.806, 40.9)),
    (-10.26, 0.116, None),  # 15
    (-10.94, 1.298, (1.893, 20.4)),
    (31.17, 1.0, None),
    (INF, 0.5, (1.517, 64.2)),
    (INF, 1.745, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    14: (-24.376, -1.0319505e-03, 1.0054363e-06, -3.0687909e-05, 3.3189233e-06, 8.1315468e-08),
    15: (-0.677274, -4.5411469e-05, 4.4909574e-05, -1.383615e-05, 1.5722116e-06, -3.6884e-09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12, 7: 14, 8: 16}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12481131B2/embodiment-1")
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
