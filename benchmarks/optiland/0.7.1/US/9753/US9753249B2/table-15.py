"""US9753249B2/table-15: miniature camera lens, 6 elements, 6.08 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 6.08 / 1.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (-9.329, 0.75, (1.544, 56)),  # 1
    (7.877, 0.821, None),
    (22.675, 1.312, (1.544, 56)),
    (-12.95, 3.566, None),
    (INF, -0.245, None),  # 5: stop
    (6.865, 1.125, (1.544, 56)),
    (7.61, 0.583, None),
    (-7.047, 1.381, (1.544, 56)),
    (-6.001, 0.1, None),
    (3.989, 3.424, (1.544, 56)),  # 10
    (-6.281, 0.112, None),
    (-10.436, 3.295, (1.66, 20.4)),
    (6.451, 1.0, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.3, None),  # 15
    (INF, 0.4, (1.517, 64.2)),
    (INF, 1.779, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    1: (-8.5655, 6.5569e-04, 1.6317e-05, 0.0),
    2: (3.2778, -6.3077e-04, -4.427e-05, 0.0),
    3: (-80.537, -2.5523e-04, -1.0758e-05, 0.0),
    4: (-7.7148, 7.6516e-04, 1.0685e-04, 0.0),
    6: (-16.37, 4.8739e-08, -2.2634e-04, 1.1611e-05),
    7: (-26.193, -4.2134e-03, 2.4983e-04, 0.0),
    8: (-9.0, 2.8678e-03, 9.2159e-05, 0.0),
    9: (-3.3132, 8.5783e-04, 4.556e-06, 0.0),
    10: (-2.2285, -7.964e-04, 1.1818e-06, 0.0),
    11: (-3.9928, -4.2599e-04, 3.6594e-06, 0.0),
    12: (4.5646, 1.2534e-03, 1.0063e-05, 0.0),
    13: (0.077587, 2.0069e-03, 9.7782e-05, -2.3197e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9753249B2/table-15")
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
