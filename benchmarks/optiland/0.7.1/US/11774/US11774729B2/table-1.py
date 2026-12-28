"""US11774729B2/table-1: wide-angle lens, 9 elements, 1.217 mm, f/1.64. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 1.217 / 1.64

ROWS = [  # radius, thickness, (index, Abbe number)
    (10.01, 0.56, (1.89, 41)),  # 1
    (4.86, 2.62, None),
    (11.69, 0.46, (1.89, 41)),
    (3.12, 3.26, None),
    (-4.71, 1.61, (1.5, 83)),  # 5
    (5.51, 0.78, None),
    (10.08, 2.07, (1.96, 32)),
    (-10.65, 3.65, None),
    (6.62, 2.38, (1.5, 83)),
    (-6.97, 0.18, None),  # 10
    (INF, 0.01, None),  # 11: stop
    (11.34, 1.72, (1.5, 83)),
    (-2.66, 0.4, (1.846, 23.77)),
    (20.13, 0.12, None),
    (7.35, 1.29, (1.6, 68)),  # 15
    (-13.04, 0.09, None),
    (-11.95, 0.83, (1.64, 25)),
    (-4.01, 0.63, None),
    (INF, 0.21, (1.52, 64)),
    (INF, 1.88, None),  # 20
    (INF, 0.4, (1.52, 64)),
    (INF, 0.45, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    17: (0.0, -3.825e-03, -1.053e-03, 5.725e-04, -4.367e-05),
    18: (-0.127, -3.311e-05, -1.245e-03, 4.998e-04, -3.294e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 9, 6: 12, 7: 13, 8: 15, 9: 17}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11774729B2/table-1")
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
# From surface 18, the last one with power.
out["bf"] = paraxial_focus(lens) + sum(thickness for _, thickness, _ in ROWS[17:-1])
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
