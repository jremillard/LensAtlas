"""US12481131B2/embodiment-2: wide-angle lens, 9 elements, 3.9 mm, f/1.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 3.9 / 1.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (18.6, 1.0, (1.729, 54.7)),  # 1
    (4.31, 3.297, None),
    (34.07, 1.26, (1.946, 17.9)),
    (-51.86, 1.114, None),
    (-6.49, 4.0, (1.802, 44.3)),  # 5
    (-8.95, -0.133, None),
    (INF, 0.233, None),  # 7: stop
    (9.2, 2.273, (1.729, 54.7)),
    (-7.46, 0.005, (1.514, 38.8)),
    (-7.46, 0.6, (1.808, 22.8)),  # 10
    (-168.88, 2.244, None),
    (6.59, 2.696, (1.788, 47.5)),
    (-51.03, 0.657, None),
    (INF, 0.09, None),
    (-22.37, 0.6, (1.893, 20.4)),  # 15
    (-29.33, 0.571, None),
    (-27.47, 0.7, (1.946, 17.9)),
    (34.01, 1.0, None),
    (INF, 0.5, (1.517, 64.2)),
    (INF, 1.299, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    15: (-39.4556, 9.7647943e-04, 4.6862034e-04, -6.7972016e-05, 3.3114915e-06, -6.5794459e-08),
    16: (-43.2444, 3.8950194e-03, 5.0999656e-04, -5.3619313e-05, 2.2754707e-06, -6.1240152e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 6: 10, 7: 12, 8: 15, 9: 17}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12481131B2/embodiment-2")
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
