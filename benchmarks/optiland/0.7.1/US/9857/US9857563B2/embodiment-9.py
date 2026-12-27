"""US9857563B2/embodiment-9: telephoto lens, 6 elements, 19.49 mm, f/2.22. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 19.49 / 2.22

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.991, None),  # 1: stop
    (8.826, 3.116, (1.544, 55.9)),
    (13.095, 0.05, None),
    (15.734, 2.892, (1.555, 44.3)),
    (11.031, 0.495, None),  # 5
    (28.496, 0.537, (1.602, 28.8)),
    (8.857, 0.05, None),
    (6.496, 3.42, (1.544, 56)),
    (-7.844, 0.05, None),
    (8.566, 2.336, (1.603, 28.6)),  # 10
    (2.961, 2.505, None),
    (-22.756, 2.093, (1.66, 20.4)),
    (-11.682, 2.0, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 3.525, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-1.0814, -1.5412e-04, 1.0601e-05, -1.4361e-06, 3.8446e-08, -2.6327e-10),
    3: (-0.31456, -4.9747e-03, 9.0216e-04, -8.4216e-05, 3.7589e-06, -6.4124e-08),
    4: (6.1668, -5.0591e-03, 9.0932e-04, -8.1666e-05, 3.6475e-06, -6.3556e-08),
    5: (-1.7237, -6.7407e-03, 8.4307e-04, -6.3731e-05, 3.0349e-06, -6.7557e-08),
    6: (15.429, -6.5057e-03, 1.0391e-03, -9.9668e-05, 5.1567e-06, -1.0942e-07),
    7: (-6.7844, -3.9882e-04, -8.5298e-05, 2.1045e-05, -1.1416e-06, 1.6615e-08),
    8: (-8.8806, 2.0527e-03, -5.4329e-04, 7.5276e-05, -4.0665e-06, 7.3555e-08),
    9: (-3.6285, 4.3819e-03, -8.2204e-04, 7.5844e-05, -3.5437e-06, 6.4495e-08),
    10: (-12.388, 4.6865e-03, -9.858e-04, 6.4957e-05, -1.854e-06, 8.1643e-09),
    11: (-2.6144, 4.8123e-03, -5.0252e-04, -3.094e-05, 1.3058e-05, -7.9535e-07),
    12: (10.847, 1.9685e-04, 7.928e-05, -1.9477e-05, 3.6749e-06, -1.8109e-07),
    13: (7.9257, 2.9031e-04, 2.878e-05, -9.5636e-07, 4.1903e-07, -1.0113e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9857563B2/embodiment-9")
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
