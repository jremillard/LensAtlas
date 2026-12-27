"""US12287458B2/embodiment-4: camera lens, 5 elements, 30.96 mm, f/3.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 30.96 / 3.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (9.311, 3.6, (1.545, 56.1)),  # 1
    (40.054, 0.575, None),
    (-79.203, 1.444, (1.71, 16)),
    (15.353, 0.312, None),
    (INF, 0.228, None),  # 5: stop
    (-46.843, 1.8, (1.669, 19.5)),
    (-9.073, 0.521, None),
    (6.494, 0.835, (1.66, 20.4)),
    (4.77, 0.76, None),
    (4.346, 0.75, (1.534, 56)),  # 10
    (4.063, 10.0, None),
    (INF, 0.56, (1.517, 64.2)),
    (INF, 9.422, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.33861, -7.9368e-06, -7.0006e-06, 1.6782e-07, -1.1316e-08, 1.7259e-10, -1.7832e-12, 0.0),
    2: (-60.859, -1.442e-04, 1.2596e-06, 6.3724e-08, -5.0164e-08, 1.7738e-09, -1.315e-11, 0.0),
    3: (49.935, -2.0954e-03, 2.338e-04, -1.661e-05, 7.3292e-07, -1.8183e-08, 1.9861e-10, 0.0),
    4: (-9.8434, -3.8754e-03, 5.1687e-04, -4.4024e-05, 2.1907e-06, -5.5738e-08, 5.5958e-10, 0.0),
    6: (-90.0, -4.3044e-05, 2.2341e-04, -2.3856e-05, 1.2404e-06, -2.3119e-08, -1.9285e-10, 8.7409e-12),
    7: (-26.851, 4.5081e-04, 1.6766e-05, -3.3066e-06, 5.1567e-07, -3.5976e-08, 1.3221e-09, -2.0349e-11),
    8: (-4.4892, 9.6803e-04, -1.5263e-04, 1.7157e-05, -1.1181e-06, 3.9403e-08, -6.7098e-10, -6.0494e-13),
    9: (-9.3447, 1.9772e-03, -2.1622e-04, 2.474e-05, -2.1064e-06, 1.0948e-07, -2.9971e-09, 2.3619e-11),
    10: (-5.7962, -8.6029e-04, -2.2009e-04, 2.1666e-05, -1.6721e-06, 9.3365e-08, -2.7777e-09, 2.6534e-11),
    11: (-2.842, -2.3943e-03, 9.0017e-06, -5.7846e-07, 2.1317e-07, -6.6348e-09, -2.2898e-10, 1.0614e-11),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12287458B2/embodiment-4")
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
