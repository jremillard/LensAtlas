"""US11650397B2/table-1: camera lens, 7 elements, 14.257 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 14.257 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (65.772, 2.5, (1.7725, 49.62)),  # 1
    (13.56, 9.131, None),
    (-25.204, 6.049, (1.8348, 42.72)),
    (-35.65, 15.173, None),
    (62.362, 4.599, (1.8042, 46.5)),  # 5
    (-62.362, 6.918, None),
    (INF, 4.0, None),  # 7: stop
    (19.35, 6.496, (1.4971, 81.56)),
    (-34.344, 3.768, None),
    (-90.178, 2.55, (1.8081, 22.76)),  # 10
    (18.264, 4.535, None),
    (26.083, 7.204, (1.5928, 68.62)),
    (-31.09, 8.682, None),
    (-45.976, 3.05, (1.7555, 45.59)),
    (-120.0, 0.5, None),  # 15
    (INF, 1.1, (1.5168, 64.17)),
    (INF, 0.5, None),
    (INF, 1.1, (1.5168, 64.17)),
    (INF, 3.388, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (-0.77205, 5.294e-06, 3.4185e-08, 0.0, 0.0),
    9: (-3.466, 2.7021e-05, -3.4495e-08, 0.0, 0.0),
    15: (0.0, -7.9572e-05, -2.2783e-07, -9.8448e-10, 1.3392e-11),
    16: (0.0, -7.5011e-05, -3.6238e-07, 1.9905e-09, 5.4521e-13),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11650397B2/table-1")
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
