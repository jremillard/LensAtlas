"""US12461342B2/table-1: miniature camera lens, 7 elements, 1.875 mm. Optiland 0.7.1.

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
    (12.832, 0.8, (1.776, 49.6)),  # 1
    (4.0, 1.729, None),
    (-38.524, 0.8, (1.623, 60.3)),
    (4.426, 1.918, None),
    (-4.155, 1.689, (1.626, 25.9)),  # 5
    (-3.009, 0.53, None),
    (-4.727, 1.493, (1.511, 68.1)),
    (-2.695, 0.11, None),
    (INF, 0.245, None),  # 9: stop
    (3.642, 1.931, (1.511, 55.1)),  # 10
    (-3.3, 0.192, None),
    (-3.159, 0.8, (1.816, 22.8)),
    (5.134, 0.152, None),
    (3.903, 2.163, (1.623, 60.3)),
    (-6.318, 0.6, None),  # 15
    (INF, 0.4, (1.519, 64.2)),
    (INF, 0.5, None),
    (INF, 0.4, (1.5, 67)),
    (INF, 0.548, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.5267e-02, -6.8019e-04, -2.2476e-05, 1.3313e-06),
    4: (0.0, 2.3233e-02, 8.3037e-04, 6.4753e-04, -2.0081e-04),
    5: (0.0, -9.8592e-03, 9.6676e-04, 1.7915e-05, 0.0),
    6: (0.0, 1.2897e-02, 1.1779e-03, -2.6412e-04, 1.2287e-04),
    7: (0.0, 9.7541e-03, -3.394e-03, 3.7675e-04, -2.218e-04),
    8: (0.0, -4.0761e-03, 2.3874e-03, -8.9545e-04, 8.6378e-05),
    10: (0.0, -5.0848e-03, 3.5525e-03, -1.0607e-03, 1.1749e-04),
    11: (0.0, -2.4222e-02, 2.0169e-02, -6.114e-03, 6.8624e-04),
    12: (0.0, -1.6512e-02, 1.4717e-02, -4.5133e-03, 5.1662e-04),
    13: (0.0, 1.1937e-03, -2.139e-03, 8.2537e-04, -8.5193e-05),
    14: (-1.6497, -4.1623e-03, 6.9459e-04, -1.234e-04, 8.9833e-06),
    15: (-10.193, -5.3531e-03, 3.5459e-03, -6.5628e-04, 3.5012e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12461342B2/table-1")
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
