"""US12339424B2/table-1: camera lens, 8 elements, 8.155 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 8.155 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.234, 1.202, (1.546, 56)),  # 1: stop
    (26.65, 0.04, None),
    (9.269, 0.285, (1.644, 23.5)),
    (4.164, 0.451, None),
    (13.849, 0.505, (1.537, 55.7)),  # 5
    (94.75, 0.331, None),
    (418.688, 0.564, (1.644, 23.5)),
    (98.526, 0.737, None),
    (-33.561, 0.431, (1.546, 56)),
    (-26.31, 0.385, None),  # 10
    (14.163, 0.452, (1.57, 37.4)),
    (4.607, 0.174, None),
    (2.377, 0.55, (1.546, 56)),
    (21.284, 0.604, None),
    (39.157, 0.52, (1.537, 55.7)),  # 15
    (2.755, 1.583, None),
    (0.21, 1.518, None),
    (0.375, -1.006742, None),
]

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 9, 6: 11, 7: 13, 8: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12339424B2/table-1")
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
