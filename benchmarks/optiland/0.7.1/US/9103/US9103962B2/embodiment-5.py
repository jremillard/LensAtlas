"""US9103962B2/embodiment-5: wide-angle lens, 6 elements, 3 mm, f/2.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 3 / 2.08

ROWS = [  # radius, thickness, (index, Abbe number)
    (100.0, 0.878, (1.535, 56.3)),  # 1
    (3.0, 2.598, None),
    (-1.592, 0.57, (1.535, 56.3)),
    (-1.664, -0.22, None),
    (INF, 0.642, None),  # 5
    (12.904, 2.16, (1.535, 56.3)),
    (-4.177, -0.011, None),
    (INF, 0.111, None),  # 8: stop
    (9.801, 2.821, (1.62, 60.3)),
    (-3.069, 0.248, None),  # 10
    (-1.581, 0.716, (1.634, 23.8)),
    (-15.161, 0.1, None),
    (3.154, 1.087, (1.535, 56.3)),
    (-100.0, 0.3, None),
    (INF, 0.3, (1.517, 64.2)),  # 15
    (INF, 0.1, None),
    (INF, 0.4, (1.517, 64.2)),
    (INF, 1.594, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.82456, 2.3352e-02, -4.4336e-03, 6.0322e-04, -6.0935e-05, 4.1834e-06, -1.6274e-07, 2.6559e-09),
    2: (-0.35592, 3.1635e-02, 2.0818e-03, -4.3207e-03, 1.7759e-03, -4.3495e-04, 5.6671e-05, -2.886e-06),
    3: (-3.3473, -6.9961e-03, 1.8961e-02, -1.3215e-02, 5.0497e-03, -1.0662e-03, 1.1757e-04, -5.3227e-06),
    4: (-4.74, 2.2548e-02, 4.5611e-03, -3.0782e-03, 6.675e-04, 1.0156e-04, -4.5737e-05, 3.6738e-06),
    6: (20.0, 8.5017e-02, -7.8975e-02, 5.5712e-02, -2.7369e-02, 8.3415e-03, -1.4003e-03, 9.7612e-05),
    7: (-23.119, -3.171e-02, 1.234e-03, 1.3494e-02, -1.323e-02, 5.7811e-03, -1.1826e-03, 8.6118e-05),
    11: (-4.6581, -6.7087e-03, -4.4225e-02, 6.0444e-02, -4.6944e-02, 2.0524e-02, -4.7138e-03, 4.4412e-04),
    12: (20.0, 6.5134e-02, -4.3657e-02, 2.6041e-02, -1.1643e-02, 3.4033e-03, -5.5576e-04, 3.7835e-05),
    13: (-7.0022, -2.0773e-02, 1.2022e-02, -6.9643e-03, 2.2108e-03, -3.5165e-04, 2.9128e-05, -1.1944e-06),
    14: (-39.267, -2.3753e-02, 1.3182e-02, -7.7446e-03, 2.7115e-03, -5.807e-04, 7.321e-05, -3.9945e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9103962B2/embodiment-5")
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
