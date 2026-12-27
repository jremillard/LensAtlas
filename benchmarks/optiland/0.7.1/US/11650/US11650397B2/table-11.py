"""US11650397B2/table-11: camera lens, 7 elements, 14.11 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 14.11 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (69.503, 1.5, (1.773, 49.62)),  # 1
    (12.132, 6.891, None),
    (-19.552, 6.214, (1.835, 43.13)),
    (-27.113, 3.304, None),
    (52.797, 3.324, (1.835, 43.13)),  # 5
    (-55.126, 9.687, None),
    (INF, 2.811, None),  # 7: stop
    (17.961, 5.432, (1.553, 71.68)),
    (-23.868, 1.423, None),
    (-101.211, 1.5, (1.808, 22.76)),  # 10
    (19.934, 6.972, None),
    (20.272, 6.096, (1.619, 63.85)),
    (-34.491, 5.846, None),
    (-22.863, 3.0, (1.81, 40.95)),
    (-120.0, 0.5, None),  # 15
    (INF, 0.5, (1.517, 64.17)),
    (INF, 0.5, None),
    (INF, 0.5, (1.517, 64.17)),
    (INF, 4.006, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (-0.772, 4.99e-08, 6.95e-09, 0.0, 0.0),
    9: (-3.47, 2.45e-05, -5.69e-08, 0.0, 0.0),
    15: (0.0, -9.06e-05, -2.41e-07, 1.27e-09, 8.58e-12),
    16: (0.0, -4.84e-05, -3.36e-07, 2.69e-09, -4.94e-12),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11650397B2/table-11")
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
