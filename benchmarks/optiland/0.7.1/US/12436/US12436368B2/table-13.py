"""US12436368B2/table-13: miniature camera lens, 7 elements, 1.91 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 1.91 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (12.103, 0.8, (1.776, 49.6)),  # 1
    (3.5, 2.524, None),
    (-5.638, 0.8, (1.539, 56)),
    (3.7, 0.692, None),
    (9.891, 1.542, (1.816, 22.8)),  # 5
    (-32.154, 0.899, None),
    (INF, 0.15, None),  # 7: stop
    (-43.765, 1.676, (1.537, 56.1)),
    (-3.0, 0.11, None),
    (4.378, 1.779, (1.537, 56.1)),  # 10
    (-10.49, 0.18, None),
    (-7.375, 0.8, (1.668, 20.4)),
    (3.913, 0.13, None),
    (3.935, 2.166, (1.539, 56)),
    (-4.837, 0.6, None),  # 15
    (INF, 0.4, (1.519, 64.2)),
    (INF, 0.5, None),
    (INF, 0.4, (1.5, 67)),
    (INF, 0.852, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.733e-02, -2.402e-03, 1.96e-04, -6.09e-06),
    4: (0.0, 1.777e-02, 2.306e-03, 1.96e-04, -1.818e-04),
    5: (0.0, 1.709e-03, 2.064e-03, 1.304e-04, -2.263e-04),
    6: (0.0, 1.129e-02, 3.172e-03, -1.08e-03, 3.442e-05),
    8: (0.0, 1.164e-02, 1.68e-03, -1.628e-03, 2.638e-04),
    9: (0.0, 2.204e-03, 1.613e-04, -9.213e-05, 0.0),
    10: (0.0, -3.264e-03, 1.667e-05, -1.711e-04, 3.227e-05),
    11: (0.0, -1.223e-02, 7.366e-03, -2.047e-03, 1.816e-04),
    12: (0.0, -1.057e-02, 7.528e-03, -2.078e-03, 1.521e-04),
    13: (0.0, -1.845e-03, 6.213e-04, -2.791e-04, 1.718e-05),
    14: (-0.6829, -1.372e-04, -6.547e-04, 9.709e-05, -7.497e-06),
    15: (-9.522, -2.086e-03, 8.044e-04, -8.544e-05, 3.506e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12436368B2/table-13")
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
