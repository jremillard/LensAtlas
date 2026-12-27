"""US10539760B2/embodiment-4: wide-angle lens, 6 elements, 4.22 mm, f/1.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 4.22 / 1.65

ROWS = [  # radius, thickness, (index, Abbe number)
    (21.088, 1.2, (1.804, 46.5)),  # 1
    (4.463, 3.788, None),
    (-8.102, 1.293, (1.657, 21.2)),
    (25.657, 0.359, None),
    (12.654, 4.15, (2.001, 25.5)),  # 5
    (-12.654, 2.199, None),
    (INF, 0.253, None),  # 7: stop
    (7.39, 2.675, (1.534, 55.9)),
    (-4.432, -0.316, None),
    (INF, 0.421, None),  # 10
    (32.043, 1.064, (1.657, 21.2)),
    (2.989, 0.332, None),
    (8.803, 1.99, (1.534, 55.9)),
    (-11.06, 3.5, None),
    (INF, 0.3, (1.517, 64.2)),  # 15
    (INF, 0.5, None),
    (INF, 0.4, (1.517, 64.2)),
    (INF, 0.91, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-9.0773, 4.9861e-04, -5.8167e-05, 1.8662e-06, 0.0),
    4: (-84.569, 3.8606e-03, -1.3951e-04, 3.8038e-06, 0.0),
    8: (-0.44574, 1.2485e-03, 4.347e-05, 2.1477e-06, -1.4914e-07),
    9: (-10.416, -1.8006e-03, 2.6134e-04, -1.6358e-05, 2.8597e-08),
    11: (-72.663, -8.7787e-03, 6.0398e-04, -3.4403e-05, 1.6662e-07),
    12: (-4.8721, 9.8449e-04, -7.734e-05, -2.1716e-06, 1.1191e-07),
    13: (-21.186, 9.1496e-03, -7.4117e-04, 3.6967e-05, -6.2998e-07),
    14: (7.4993, 2.7731e-03, 5.1329e-05, 1.7064e-05, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10539760B2/embodiment-4")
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
