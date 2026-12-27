"""US9316809B2/embodiment-9: miniature camera lens, 4 elements, 2.9 mm, f/2.22. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.9 / 2.22

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.157, None),  # 1: stop
    (1.249, 0.737, (1.542, 62.9)),
    (-10.372, 0.183, None),
    (-1.12, 0.354, (1.607, 26.6)),
    (-1.064, 0.259, None),  # 5
    (-1.416, 0.47, (1.633, 23.4)),
    (-4.134, 0.079, None),
    (1.191, 0.468, (1.566, 40.2)),
    (0.933, 0.4, None),
    (INF, 0.175, (1.517, 64.2)),  # 10
    (INF, 0.378, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.2792, 4.1974e-02, 7.8859e-02, -7.5859e-01, 1.508e+00, -4.2982e-01, -3.9443e+00, 3.1711e+00),
    3: (-90.0, -2.22e-01, -6.3646e-01, 1.3498e+00, -4.0193e+00, 1.058e+01, -1.3758e+01, 6.1682e+00),
    4: (-2.2607, -1.0609e-01, -6.4946e-01, 4.046e+00, -8.3469e+00, 1.1468e+01, -1.0909e+01, 4.734e+00),
    5: (-3.6378, 3.0666e-01, -5.6677e-01, 1.9635e+00, -6.1412e-01, -3.3424e+00, 5.292e+00, -2.282e+00),
    6: (-5.8827, 9.5466e-01, -3.4163e+00, 7.8472e+00, -1.2275e+01, 1.1054e+01, -4.6976e+00, 3.1413e-01),
    7: (-1.0, 1.8918e-01, -2.9602e-01, 4.0334e-01, -4.1264e-01, 2.5861e-01, -8.724e-02, 1.1888e-02),
    8: (-8.4802, -5.9132e-01, 6.8142e-01, -6.2162e-01, 4.4141e-01, -1.9383e-01, 4.4729e-02, -4.134e-03),
    9: (-6.1255, -3.1366e-01, 3.1046e-01, -2.5931e-01, 1.4629e-01, -5.2586e-02, 1.05e-02, -8.5973e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9316809B2/embodiment-9")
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
