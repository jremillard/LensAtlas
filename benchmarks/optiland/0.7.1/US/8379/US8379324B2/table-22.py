"""US8379324B2/table-22: miniature camera lens, 5 elements, 4.43 mm, f/2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.43 / 2.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.261, None),  # 1: stop
    (1.48092, 0.544, (1.544, 55.9)),
    (81.2722, 0.053, None),
    (5.0483, 0.263, (1.65, 21.4)),
    (1.95796, 0.477, None),  # 5
    (-6.1675, 0.497, (1.544, 55.9)),
    (-3.7732, 0.355, None),
    (-4.1165, 1.018, (1.544, 55.9)),
    (-1.09987, 0.347, None),
    (-0.96179, 0.335, (1.544, 55.9)),  # 10
    (-17.2117, 0.6, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.286, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.479847, 2.6897e-02, 2.12348e-02, -1.35494e-02, 4.2963e-02, -3.08309e-02, 1.47229e-02, 0.0),
    3: (0.0, 4.28222e-02, -1.24274e-02, 3.15467e-02, -4.50252e-02, 1.79904e-02, -1.63474e-02, 0.0),
    4: (-5.0, 7.93145e-03, 1.73523e-02, -2.53967e-02, 5.24752e-02, -1.13257e-01, 1.5618e-02, 0.0),
    5: (-1.28734, 2.31891e-02, 6.5889e-02, 2.38277e-02, -4.81567e-03, 1.75175e-02, 1.20738e-03, 0.0),
    6: (-5.0, -1.0361e-01, 5.14651e-02, -1.2347e-01, 8.45489e-02, 1.24324e-02, 3.12046e-02, 0.0),
    7: (-3.68087, -1.51522e-01, 4.70183e-02, -8.12518e-02, 5.53698e-02, -3.26902e-02, 1.64786e-02, 0.0),
    8: (10.0645, -1.51042e-01, 4.63751e-02, -1.21211e-03, -1.20053e-02, 1.10281e-02, -4.95565e-03, 0.0),
    9: (-0.798743, 6.84111e-02, -1.71058e-02, 3.25058e-02, -1.23175e-02, 1.07314e-03, 1.1061e-04, 0.0),
    10: (-1.58165, 1.21321e-01, -4.27485e-02, 7.52027e-03, -6.438e-04, 5.80897e-05, -4.05881e-06, -4.2949e-08),
    11: (-1.0, 1.66915e-02, -1.50486e-02, 2.34732e-03, -1.79566e-05, -3.22185e-05, -2.36412e-06, 8.19756e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8379324B2/table-22")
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
