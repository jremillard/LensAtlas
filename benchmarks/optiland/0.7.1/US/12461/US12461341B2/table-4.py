"""US12461341B2/table-4: wide-angle lens, 8 elements, 6.236 mm, f/1.64. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5  # not given in the patent
EPD = 6.236 / 1.64

ROWS = [  # radius, thickness, (index, Abbe number)
    (-119.871, 0.7, (1.6, 67)),  # 1
    (4.429, 1.652, None),
    (32.546, 2.853, (2, 16.5)),
    (203.644, 0.788, None),
    (INF, 1.734, None),  # 5: stop
    (20.801, 2.379, (1.6, 65)),
    (-9.236, 0.057, None),
    (72.087, 2.544, (1.5, 90)),
    (-9.148, 0.057, None),
    (-11.478, 0.471, (1.8, 30)),  # 10
    (15.0, 0.855, None),
    (25.0, 3.796, (1.9, 40)),
    (-12.046, 0.057, None),
    (22.703, 3.827, (1.75, 50)),
    (-14.34, 0.057, None),  # 15
    (-22.607, 2.601, (1.8, 25)),
    (14.414, 5.572, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (-1.48, -4.31e-04, -6.29e-06, 9.89e-07, -1.88e-08),
    7: (0.273, -2.33e-04, -4.96e-06, 5.19e-07, 4.72e-10),
    12: (-12.4, -6.18e-05, 4.16e-08, 1.7e-07, -2.06e-09),
    13: (-0.73, 9.99e-05, -9.26e-07, 6.13e-08, 5.65e-10),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14, 8: 16}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12461341B2/table-4")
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
out["bf"] = paraxial_focus(lens)
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
