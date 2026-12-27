"""US8355215B2/example-5: camera lens, 6 elements, 8.82 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 8.82 / 1.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (8.4998, 2.0, (1.58913, 61.1)),  # 1
    (4.1128, 2.2968, None),
    (8.0308, 3.0634, (1.883, 40.8)),
    (-16.6106, 0.2578, None),
    (INF, 0.7074, None),  # 5: stop
    (-10.0292, 0.8, (1.92286, 18.9)),
    (17.0, 0.4, None),
    (INF, 2.9, (1.83598, 45.5)),
    (-7.0107, 0.15, None),
    (23.0, 3.0, (1.83588, 44.2)),  # 10
    (-12.0, 1.0, None),
    (-6.0962, 0.8, (1.71764, 29.4)),
    (-39.9997, 4.1501, None),
]

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8355215B2/example-5")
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
