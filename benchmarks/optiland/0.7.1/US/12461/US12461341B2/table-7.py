"""US12461341B2/table-7: wide-angle lens, 8 elements, 6.232 mm, f/1.64. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5  # not given in the patent
EPD = 6.232 / 1.64

ROWS = [  # radius, thickness, (index, Abbe number)
    (-402.26, 0.7, (1.6, 70)),  # 1
    (4.549, 1.694, None),
    (44.926, 1.186, (2, 17)),
    (-398.15, 1.497, None),
    (INF, 2.601, None),  # 5: stop
    (19.203, 3.59, (1.6, 60)),
    (-7.508, 0.105, None),
    (-92.012, 2.592, (1.5, 90)),
    (-11.13, 0.098, None),
    (-13.981, 0.498, (1.8, 25)),  # 10
    (13.981, 0.508, None),
    (20.009, 3.45, (1.9, 40)),
    (-14.022, 0.089, None),
    (26.004, 3.592, (1.7, 50)),
    (-14.409, 0.063, None),  # 15
    (-18.43, 2.474, (1.7, 30)),
    (14.209, 5.205, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (3.3, -3.98e-04, 2.25e-06, -8.19e-08, 3.46e-10),
    7: (-0.373, 1.61e-04, -4.95e-06, 1.43e-07, -2.36e-09),
    12: (0.171, 1.8e-05, -8.88e-07, 1.85e-08, -5.55e-12),
    13: (-0.577, 9.89e-05, -4.86e-08, 1.47e-08, -1.42e-10),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14, 8: 16}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12461341B2/table-7")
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
