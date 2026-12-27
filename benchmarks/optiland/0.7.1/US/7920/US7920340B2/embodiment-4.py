"""US7920340B2/embodiment-4: miniature camera lens, 4 elements, 6.14 mm, f/2.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.14 / 2.85

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.324, None),  # 1: stop
    (1.91107, 0.899, (1.544, 55.9)),
    (-29.4597, 0.073, None),
    (-32.8263, 0.365, (1.632, 23.4)),
    (4.0572, 1.138, None),  # 5
    (-2.11102, 1.354, (1.53, 55.8)),
    (-1.51931, 0.54, None),
    (5.1224, 0.523, (1.53, 55.8)),
    (1.86351, 0.78, None),
    (INF, 0.3, (1.517, 64.2)),  # 10
    (INF, 1.032, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.0912349, 3.36879e-03, -6.02694e-05, 2.12558e-03, -2.50251e-03, 0.0, 0.0, 0.0),
    3: (-10755.2, -8.48082e-03, -9.08945e-03, 5.57279e-03, -5.21655e-03, 0.0, 0.0, 0.0),
    4: (-15929.6, 7.84874e-03, -1.24808e-02, 8.58581e-03, -3.0237e-03, 0.0, 0.0, 0.0),
    5: (4.10612, 2.93045e-02, 4.33748e-03, -5.64936e-03, 1.07016e-02, 0.0, 0.0, 0.0),
    6: (-1.69217, -5.14203e-02, -1.61437e-02, 2.83906e-04, 7.72158e-04, -8.85615e-04, -2.13268e-04, 6.08573e-05),
    7: (-0.734531, 1.85378e-02, -5.49788e-03, 1.37876e-04, 9.89693e-05, 6.08222e-05, 6.95766e-06, -3.81889e-06),
    8: (-119.382, -2.55418e-02, 3.88293e-03, -8.80418e-05, -1.42986e-05, -4.16478e-07, 8.13481e-08, -1.59776e-09),
    9: (-9.26066, -2.37298e-02, 2.48234e-03, -1.98307e-04, 9.87774e-06, 1.2324e-07, -4.0145e-08, -1.07759e-09),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US7920340B2/embodiment-4")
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
