"""US9798112B2/embodiment-7: miniature camera lens, 7 elements, 3.86 mm, f/1.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.86 / 1.65

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.432, None),  # 1: stop
    (1.804, 0.658, (1.544, 55.9)),
    (11.903, 0.07, None),
    (2.403, 0.22, (1.639, 23.5)),
    (1.512, 0.245, None),  # 5
    (3.43, 0.328, (1.544, 55.9)),
    (4.094, 0.18, None),
    (6.413, 0.43, (1.544, 55.9)),
    (-12.887, 0.27, None),
    (-1.813, 0.27, (1.639, 23.5)),  # 10
    (-2.986, 0.035, None),
    (2.152, 0.455, (1.544, 55.9)),
    (2.28, 0.241, None),
    (1.425, 0.601, (1.544, 55.9)),
    (1.253, 0.5, None),  # 15
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.142, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.17198, 3.6228e-03, -2.0408e-02, 5.0675e-02, -6.6396e-02, 4.4585e-02, -1.2125e-02, 0.0),
    3: (-65.821, -1.4631e-01, 3.714e-01, -4.9646e-01, 3.8237e-01, -1.5624e-01, 2.4322e-02, 0.0),
    4: (-22.211, -1.8333e-01, 4.0431e-01, -5.1347e-01, 3.8365e-01, -1.563e-01, 2.564e-02, 0.0),
    5: (-11.642, 1.1828e-01, -2.4427e-01, 4.9181e-01, -5.5861e-01, 3.2621e-01, -7.3615e-02, 0.0),
    6: (-6.8144, -6.1205e-03, -8.0501e-03, 3.0308e-02, -5.2573e-02, 2.3947e-02, -3.4618e-03, 0.0),
    7: (-18.913, -9.0401e-03, -1.1409e-02, -6.0727e-03, -8.0577e-03, -8.7548e-12, 0.0, 0.0),
    8: (-90.0, -2.9942e-02, -3.3768e-02, -1.3263e-02, 2.6773e-03, 8.8115e-12, 0.0, 0.0),
    9: (66.483, -1.2128e-01, 1.1903e-01, -1.1038e-01, -1.1959e-01, 3.0655e-01, -2.0549e-01, 4.5153e-02),
    10: (0.71981, -4.4294e-02, 2.6399e-01, -4.1728e-01, 3.9961e-01, -1.718e-01, 2.4453e-02, 0.0),
    11: (-2.2342, -1.7692e-01, 2.6741e-01, -2.9964e-01, 2.1867e-01, -8.0591e-02, 1.1514e-02, 0.0),
    12: (-8.2784, -4.5219e-02, 3.9095e-02, -8.2337e-02, 5.0063e-02, -1.8359e-02, 3.0344e-03, 0.0),
    13: (-19.081, -5.1072e-03, 9.3768e-03, -2.704e-02, 1.126e-02, -1.7059e-03, 8.2168e-05, 0.0),
    14: (-2.5314, -3.8116e-01, 1.91e-01, -5.8397e-02, 1.3532e-02, -2.2712e-03, 2.3103e-04, -1.0338e-05),
    15: (-1.618, -2.8518e-01, 1.6705e-01, -7.518e-02, 2.2739e-02, -4.1799e-03, 4.149e-04, -1.6938e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9798112B2/embodiment-7")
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
