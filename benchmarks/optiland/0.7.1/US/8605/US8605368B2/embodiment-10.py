"""US8605368B2/embodiment-10: miniature camera lens, 5 elements, 2.84 mm, f/2.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.84 / 2.7

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.035, None),  # 1: stop
    (1.22079, 0.587, (1.544, 55.9)),
    (-3.5043, 0.077, None),
    (-2.09984, 0.16, (1.64, 23.3)),
    (-47.3261, 0.234, None),  # 5
    (-1.6434, 0.226, (1.583, 30.2)),
    (-1.38919, 0.23, None),
    (-2.55319, 0.314, (1.544, 55.9)),
    (-1.37939, 0.236, None),
    (1.92629, 0.299, (1.535, 56.3)),  # 10
    (0.69655, 0.49, None),
    (INF, 0.147, (1.517, 64.2)),
    (INF, 0.247, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.45145, 6.69826e-02, -8.25825e-02, -1.95442e-01, -3.48209e-01, 0.0, 0.0, 0.0),
    3: (-29.5541, -2.95653e-01, -3.06119e-02, -2.87976e-01, 3.14311e-01, 0.0, 0.0, 0.0),
    4: (0.253165, -3.86671e-02, 1.16756e-01, 2.84334e-01, 0.0, 0.0, 0.0, 0.0),
    5: (-90.0, 2.15193e-02, 1.48614e-01, -8.65715e-02, 0.0, 0.0, 0.0, 0.0),
    6: (0.802149, -2.97349e-01, 2.06754e-01, 1.11101e+00, -5.71789e-01, 0.0, 0.0, 0.0),
    7: (0.337781, -9.36626e-02, 2.74801e-01, 2.33374e-01, 8.38313e-01, 0.0, 0.0, 0.0),
    8: (0.0787664, 5.61352e-01, -1.18837e+00, 1.38383e+00, -1.40689e+00, 5.32774e-01, 0.0, 0.0),
    9: (-10.3709, 3.32988e-01, -2.53826e-01, 2.45149e-03, -2.14373e-01, 4.48525e-01, -2.77684e-01, 5.49272e-02),
    10: (-90.0, -4.21703e-01, 3.67457e-01, -1.59375e-01, 4.23725e-02, -6.29482e-03, -1.02976e-04, 0.0),
    11: (-7.98384, -2.47295e-01, 1.56141e-01, -7.84736e-02, 2.07709e-02, -2.16893e-03, -8.15775e-05, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8605368B2/embodiment-10")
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
