"""US8355215B2/example-4: camera lens, 6 elements, 8.88 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 8.88 / 1.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (12.9938, 2.0504, (1.58913, 61.1)),  # 1
    (5.1814, 1.3492, None),
    (7.4942, 2.7, (1.883, 40.8)),
    (-26.9257, 0.25, None),
    (INF, 1.5804, None),  # 5: stop
    (-6.4188, 0.9794, (1.92286, 18.9)),
    (18.9989, 0.4, None),
    (INF, 2.9, (1.85026, 32.3)),
    (-6.5698, 0.15, None),
    (11.0014, 3.0264, (1.755, 52.3)),  # 10
    (-11.0014, 1.0, None),
    (-7.4967, 0.8372, (1.84666, 23.8)),
    (-69.4406, 4.2332, None),
]

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8355215B2/example-4")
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
