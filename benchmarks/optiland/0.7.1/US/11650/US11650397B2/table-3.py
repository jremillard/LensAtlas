"""US11650397B2/table-3: camera lens, 7 elements, 14.268 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 14.268 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (62.561, 2.518, (1.773, 49.62)),  # 1
    (13.565, 9.077, None),
    (-27.214, 5.9, (1.835, 42.72)),
    (-42.497, 15.027, None),
    (61.159, 4.691, (1.804, 46.5)),  # 5
    (-61.159, 7.788, None),
    (INF, 4.0, None),  # 7: stop
    (19.14, 6.496, (1.497, 81.56)),
    (-35.374, 3.858, None),
    (-96.821, 2.55, (1.808, 22.76)),  # 10
    (18.101, 4.458, None),
    (26.191, 7.327, (1.593, 68.62)),
    (-29.622, 8.772, None),
    (-42.943, 3.05, (1.756, 45.59)),
    (-120.0, 0.5, None),  # 15
    (INF, 1.1, (1.517, 64.17)),
    (INF, 0.5, None),
    (INF, 1.1, (1.517, 64.17)),
    (INF, 3.388, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (-0.772, 5.01e-06, 3.53e-08, 0.0, 0.0),
    9: (-3.47, 2.8e-05, -3.4e-08, 0.0, 0.0),
    14: (0.0, -8.19e-05, -1.97e-07, -7.33e-10, 1.23e-11),
    15: (0.0, -8.14e-05, -3.05e-07, 1.95e-09, 4.71e-13),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11650397B2/table-3")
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
