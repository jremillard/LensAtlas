"""US8355215B2/example-7: camera lens, 6 elements, 8.43 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 8.43 / 1.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (8.4988, 1.8, (1.58913, 61.1)),  # 1
    (3.8706, 1.7493, None),
    (8.7083, 3.009, (1.883, 40.8)),
    (-17.9997, 1.0642, None),
    (-11.9847, 0.8156, (1.92286, 18.9)),  # 5
    (17.0, 0.2, None),
    (INF, 0.2, None),  # 7: stop
    (INF, 2.9205, (1.883, 40.8)),
    (-6.8698, 0.15, None),
    (22.9994, 3.1001, (1.883, 40.8)),  # 10
    (-11.6623, 1.1, None),
    (-6.9111, 0.8014, (1.92286, 18.9)),
    (-49.9999, 4.1743, None),
]

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8355215B2/example-7")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == stop,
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
