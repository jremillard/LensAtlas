"""US9791666B2/embodiment-4: miniature camera lens, 4 elements, 4.99 mm, f/2.27. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.99 / 2.27

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.419, 0.86, (1.528, 55.7)),  # 1
    (-9.12, -0.086, None),
    (INF, 0.162, None),  # 3: stop
    (11.952, 0.232, (1.621, 23.5)),
    (2.093, 1.626, None),  # 5
    (-3.567, 0.25, (1.621, 23.5)),
    (-2.378, 0.08, None),
    (-1.3, 0.28, (1.537, 55.9)),
    (-3.861, 0.3, None),
    (INF, 0.3, (1.51, 64.2)),  # 10
    (INF, 0.51, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-4.4721, 1.779e-01, -1.7115e-01, 2.0481e-01, -2.0709e-01, 1.0085e-01, -2.3594e-02),
    2: (8.485, -3.1581e-02, 2.7897e-01, -6.1422e-01, 5.1376e-01, -1.8667e-01, 1.99e-02),
    4: (48.894, 9.0735e-02, 1.945e-01, 1.1442e-01, -1.2658e+00, 1.7023e+00, -6.8302e-01),
    5: (1.0795, 2.0031e-01, -5.3754e-01, 3.7872e+00, -1.0451e+01, 1.353e+01, -6.4325e+00),
    6: (-3.1159, -1.9238e-01, -1.1593e-01, -1.3999e+00, 3.9815e+00, -5.7848e+00, 3.2345e+00),
    7: (-0.18026, 4.4412e-01, -6.9561e-01, -1.1681e+00, 2.771e+00, -2.2943e+00, 8.0194e-01),
    8: (-0.35734, 9.3218e-01, -1.444e+00, 7.2257e-01, -2.06e-02, 1.0073e-01, -7.9213e-02),
    9: (-1.0419, 1.846e-01, -5.8474e-01, 8.5458e-01, -6.4057e-01, 1.9913e-01, -6.3669e-03),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9791666B2/embodiment-4")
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
