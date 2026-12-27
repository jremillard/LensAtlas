"""US8355215B2/example-1: camera lens, 6 elements, 8.46 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 8.46 / 1.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (8.6572, 1.79, (1.58913, 61.1)),  # 1
    (3.9432, 1.67, None),
    (8.7006, 3.03, (1.883, 40.8)),
    (-18.0073, 0.37, None),
    (INF, 0.71, None),  # 5: stop
    (-11.5705, 0.95, (1.92286, 18.9)),
    (17.0984, 0.4, None),
    (INF, 2.9, (1.883, 40.8)),
    (-6.8482, 0.15, None),
    (22.978, 3.1, (1.883, 40.8)),  # 10
    (-11.7631, 1.08, None),
    (-7.1302, 0.83, (1.92286, 18.9)),
    (-50.0658, 4.1955, None),
]

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8355215B2/example-1")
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
