"""US10048466B2/embodiment-8: wide-angle lens, 6 elements, 2.26 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 2.26 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (31.963, 0.6, (1.729, 54.5)),  # 1
    (3.741, 10.203, None),
    (-25.971, 2.373, (1.634, 23.8)),
    (77.228, 0.1, None),
    (5.753, 4.0, (1.847, 23.8)),  # 5
    (4.006, 0.55, None),
    (4.36, 2.231, (1.754, 52.3)),
    (363.636, 0.03, None),
    (INF, 0.07, None),  # 9: stop
    (4.953, 3.564, (1.62, 60.3)),  # 10
    (-4.047, 0.08, None),
    (-5.503, 0.76, (1.66, 20.4)),
    (11.224, 1.7, None),
    (INF, 0.85, (1.517, 64.2)),
    (INF, 0.906, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8
    1: (-11.383, -6.7079e-05, 3.4287e-07, 0.0),
    2: (-0.52071, 4.231e-05, 2.3264e-06, 0.0),
    3: (-16.15, 4.8297e-04, 3.4685e-05, -1.0111e-06),
    4: (-20.0, 9.9625e-04, 4.426e-05, -8.9563e-07),
    7: (-0.34884, 0.0, 0.0, 0.0),
    8: (10.0, 0.0, 0.0, 0.0),
    12: (4.6965, -9.825e-03, 1.1297e-03, 7.848e-05),
    13: (-10.246, -4.8662e-03, 1.3558e-03, -3.8728e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10048466B2/embodiment-8")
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
