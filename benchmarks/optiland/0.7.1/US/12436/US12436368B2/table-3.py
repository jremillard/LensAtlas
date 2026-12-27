"""US12436368B2/table-3: miniature camera lens, 7 elements, 1.909 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 1.909 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (11.785, 0.8, (1.776, 49.6)),  # 1
    (3.5, 2.098, None),
    (-10.495, 0.8, (1.539, 56)),
    (3.774, 1.004, None),
    (-13.599, 1.506, (1.751, 24.8)),  # 5
    (-4.807, 0.778, None),
    (INF, 0.245, None),  # 7: stop
    (-7.357, 1.788, (1.539, 56)),
    (-3.076, 0.11, None),
    (4.247, 1.913, (1.537, 56.1)),  # 10
    (-3.815, 0.18, None),
    (-4.038, 0.8, (1.668, 20.4)),
    (5.141, 0.601, None),
    (4.78, 2.081, (1.539, 56)),
    (-6.131, 0.6, None),  # 15
    (INF, 0.4, (1.519, 64.2)),
    (INF, 0.5, None),
    (INF, 0.4, (1.5, 67)),
    (INF, 0.396, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.706e-02, -2.689e-03, 1.891e-04, -4.686e-06),
    4: (0.0, 3.017e-02, -3.241e-04, 5.084e-04, -2.01e-04),
    5: (0.0, 5.072e-03, 1.332e-03, -1.641e-04, -9.119e-05),
    6: (0.0, 1.205e-02, 2.749e-04, -4.299e-04, 2.965e-05),
    8: (0.0, 1.67e-02, -4.957e-03, 4.041e-04, -1.049e-04),
    9: (0.0, 8.562e-04, -7.523e-05, -8.744e-05, 0.0),
    10: (0.0, -6.579e-03, 5.735e-04, 7.225e-05, -5.93e-06),
    11: (0.0, -1.326e-02, 8.382e-03, -1.726e-03, 1.2e-04),
    12: (0.0, -7.668e-03, 5.976e-03, -1.56e-03, 9.371e-05),
    13: (0.0, 3.565e-03, -1.681e-03, 2.111e-04, -1.299e-05),
    14: (-0.7237, -2.606e-03, 2.82e-04, -1.405e-05, -2.104e-06),
    15: (-15.41, -5.91e-03, 1.481e-03, -1.341e-04, 2.281e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12436368B2/table-3")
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
