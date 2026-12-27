"""US8355215B2/example-6: camera lens, 6 elements, 8.87 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 8.87 / 1.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (8.4997, 2.0, (1.58913, 61.1)),  # 1
    (4.1863, 2.1989, None),
    (8.0259, 3.0022, (1.83481, 42.7)),
    (-17.7358, 0.2556, None),
    (INF, 0.7, None),  # 5: stop
    (-8.1279, 0.8, (1.92286, 18.9)),
    (26.4571, 0.4003, None),
    (INF, 2.9, (1.834, 37.2)),
    (-6.8778, 0.15, None),
    (15.9999, 2.85, (1.7725, 49.6)),  # 10
    (-11.0362, 1.0, None),
    (-6.1322, 0.8, (1.7552, 27.5)),
    (-69.4406, 4.4926, None),
]

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8355215B2/example-6")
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
