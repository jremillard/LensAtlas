"""US9880396B2/embodiment-2: miniature camera lens, 6 elements, 0.619 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 0.619 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (142.8774, 7.063618, (1.565, 58)),  # 1
    (15.35861, 33.9904, None),
    (-16.2725, 9.930898, (1.565, 58)),
    (4.97024, 8.893199, None),
    (7.8305, 3.58333, (1.632, 23.4)),  # 5
    (155.7821, 6.217745, None),
    (INF, 1.040634, None),  # 7: stop
    (7.67417, 2.376676, (1.565, 58)),
    (-2.38325, 0.112276, None),
    (-2.94708, 0.594798, (1.632, 23.4)),  # 10
    (9.02522, 0.961632, None),
    (6.8787, 5.587103, (1.565, 54.5)),
    (-1.04562, 0.5, None),
    (INF, 0.85, (1.517, 64.13)),
    (INF, 0.018668, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-18.7187, -1.85104e-05, -4.04688e-09, 1.39611e-11, -2.28472e-14),
    2: (-0.757501, -1.66718e-06, 1.44638e-08, 2.32209e-11, -9.81843e-14),
    3: (-49.97502, 0.0, 0.0, 0.0, 0.0),
    4: (-0.697235, -4.94812e-04, -6.42619e-06, 1.34922e-07, -1.85047e-09),
    5: (0.497587, -5.64379e-05, -8.56689e-06, 1.45026e-07, 1.95391e-09),
    6: (-46.612966, 4.10019e-04, 4.35034e-06, 1.04281e-07, 1.60744e-08),
    8: (-32.610158, 8.60989e-03, -1.86833e-03, 2.07143e-04, -2.51947e-05),
    9: (-2.812885, 1.1363e-03, 7.37866e-04, -4.55259e-05, 4.28022e-06),
    10: (-1.662291, -4.316e-04, 3.10523e-04, -2.83382e-05, 5.27478e-06),
    11: (-50.0, -1.26448e-03, 2.80403e-04, 6.16877e-05, -5.66085e-06),
    12: (-0.466737, -1.47496e-04, 1.95982e-06, 3.21148e-06, -1.33963e-07),
    13: (-3.324712, 2.68338e-03, -1.2222e-06, 1.89617e-06, -1.79609e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9880396B2/embodiment-2")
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
