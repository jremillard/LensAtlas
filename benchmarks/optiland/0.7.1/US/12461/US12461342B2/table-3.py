"""US12461342B2/table-3: miniature camera lens, 7 elements, 1.875 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 1.875 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (12.458, 0.8, (1.776, 49.6)),  # 1
    (4.143, 1.673, None),
    (188.86, 0.8, (1.623, 60.3)),
    (3.61, 1.998, None),
    (-4.17, 1.638, (1.626, 25.9)),  # 5
    (-3.0, 0.604, None),
    (-4.735, 1.503, (1.517, 67.6)),
    (-2.733, 0.11, None),
    (INF, 0.164, None),  # 9: stop
    (3.547, 1.96, (1.504, 56.3)),  # 10
    (-3.3, 0.194, None),
    (-3.191, 0.8, (1.816, 22.8)),
    (5.224, 0.16, None),
    (3.9, 2.18, (1.623, 60.3)),
    (-6.418, 0.6, None),  # 15
    (INF, 0.4, (1.519, 64.2)),
    (INF, 0.5, None),
    (INF, 0.4, (1.5, 67)),
    (INF, 0.516, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.3139e-02, -4.6403e-04, -4.2017e-05, 2.0748e-06),
    4: (0.0, 2.2534e-02, 4.476e-04, 1.0026e-03, -2.6068e-04),
    5: (0.0, -7.4457e-03, 8.4544e-04, -1.015e-05, 0.0),
    6: (0.0, 1.4067e-02, 3.154e-04, 1.101e-05, 5.8665e-05),
    7: (0.0, 1.158e-02, -4.7383e-03, 7.753e-04, -2.8293e-04),
    8: (0.0, -4.0971e-03, 2.6901e-03, -1.0179e-03, 1.0317e-04),
    10: (0.0, -5.9569e-03, 4.0665e-03, -1.1579e-03, 1.2596e-04),
    11: (0.0, -2.4574e-02, 2.074e-02, -6.3321e-03, 7.1799e-04),
    12: (0.0, -1.5702e-02, 1.4283e-02, -4.6558e-03, 5.6682e-04),
    13: (0.0, 1.5776e-03, -2.0422e-03, 7.4109e-04, -7.0181e-05),
    14: (-1.7629, -5.6379e-03, 1.1851e-03, -1.8062e-04, 1.0284e-05),
    15: (-7.3794, -5.0998e-03, 3.096e-03, -5.4106e-04, 2.6293e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12461342B2/table-3")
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


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


lens = build(ROWS, EPD)
out = {"f": value(lens.paraxial.f2())}
# From surface 15, the last one with power.
out["bf"] = paraxial_focus(lens) + sum(thickness for _, thickness, _ in ROWS[14:-1])
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
