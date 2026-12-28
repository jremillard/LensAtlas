"""US10274702B1/embodiment-1: miniature camera lens, 7 elements, 3.803 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.803 / 2.2
HALF_FIELD = 38.425

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.076, None),  # 1: stop
    (1.5229, 0.212, (1.6713, 19.24)),
    (1.2186, 0.061, None),
    (2.0362, 0.466, (1.713, 53.94)),
    (19.0316, 0.03, None),  # 5
    (3.5624, 0.212, (1.6713, 19.24)),
    (2.7138, 0.445, None),
    (12.9854, 0.385, (1.7225, 29.23)),
    (5.601, 0.169, None),
    (-9.5511, 1.106, (1.5352, 56.09)),  # 10
    (-0.9893, 0.03, None),
    (-31.2685, 0.26, (1.5352, 56.09)),
    (19.6287, 0.344, None),
    (200.164, 0.305, (1.5352, 56.09)),
    (1.208, 0.525, None),  # 15
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.5, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-2.781, -2.751e-02, -1.1061e-02, 6.7009e-02, -2.438e-01, 2.677e-01, -1.5815e-01, 4.7769e-02),
    3: (-2.7904, -3.041e-02, 1.5976e-02, -2.303e-01, 4.5553e-01, -6.1436e-01, 4.5074e-01, -1.285e-01),
    4: (-9.8742, 1.0734e-01, -9.9603e-02, 1.9757e-02, 1.8753e-01, -6.5209e-02, -1.3204e-01, 8.2914e-02),
    5: (101.2, 8.8087e-03, -1.5102e-01, 3.938e-01, -3.0446e-01, 2.3024e-01, -2.0711e-01, 3.9324e-02),
    6: (0.0, -1.5559e-02, -2.0741e-01, 4.7706e-01, -5.3419e-01, 2.9785e-01, -1.7723e-01, 3.5308e-02),
    7: (0.0, -4.4862e-02, 3.5846e-03, -2.1815e-02, 4.9694e-02, 1.7156e-03, -1.4118e-01, 1.1808e-01),
    8: (-97.236, -1.2958e-01, -5.2207e-03, -2.0631e-02, 3.0353e-02, 2.2199e-02, -3.066e-02, 8.8989e-03),
    9: (6.6243, -9.1855e-02, 3.4102e-03, 3.1665e-03, 7.7611e-04, 1.9405e-03, -1.2183e-03, -8.7827e-05),
    10: (0.4583, 1.2088e-02, 2.3018e-02, -9.1889e-03, -4.1279e-04, 8.4313e-04, 1.1934e-05, -6.7195e-05),
    11: (-3.0353, -7.4173e-02, 3.0834e-02, -6.3976e-04, -3.0677e-04, -6.7219e-05, -1.9982e-05, 5.9495e-06),
    12: (84.575, -1.2837e-02, 1.4019e-03, -3.7074e-04, -3.22e-04, 8.1181e-06, 5.6512e-06, 3.9531e-07),
    13: (22.073, -3.9407e-03, 2.4027e-04, 1.3186e-05, 8.2698e-06, 1.7972e-06, -1.0303e-07, -1.4749e-07),
    14: (-98.983, -1.0191e-02, 3.2981e-04, 2.0595e-04, 1.2013e-05, -1.3259e-06, -4.7328e-07, -6.1885e-08),
    15: (-7.0593, -2.2384e-02, 3.1855e-03, -3.3313e-04, -2.9525e-06, 1.5569e-06, 1.9343e-07, -3.7194e-08),
}  # fmt: skip

ELEMENTS = {2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10274702B1/embodiment-1")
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
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


lens = build(ROWS, EPD, HALF_FIELD)
out = {"f": value(lens.paraxial.f2())}
out["ih"] = chief_ray_height(lens)
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
