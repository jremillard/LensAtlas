"""US7317581B2/table-8: zoom lens, 10 elements, 10.71 to 17.7 mm, f/3.6 to 4.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, d9, d19
    1: (10.71, 3.6, 17.59, 38.984095),
    2: (14.0, 4.2, 10.77, 45.636341),
    3: (17.7, 4.8, 6.13, 53.110875),
}


def rows(d9, d19):
    """Surfaces 1 to 19: radius, thickness, (index, Abbe number)."""
    return [
        (91.097, 1.7, (1.72916, 54.7)),  # 1
        (19.094, 8.37, None),
        (24.296, 1.5, (1.7725, 49.6)),
        (15.375, 6.67, None),
        (-102.618, 1.5, (1.804, 46.6)),  # 5
        (20.055, 0.84, None),
        (19.572, 9.39, (1.69895, 30.1)),
        (-15.0, 1.2, (1.804, 46.6)),
        (-775.094, d9, None),
        (INF, 1.2, None),  # 10: stop
        (107.747, 2.45, (1.65128, 38.3)),
        (-76.232, 0.1, None),
        (25.406, 4.48, (1.497, 81.6)),
        (-15.138, 6.54, (1.883, 40.8)),
        (-35.872, 2.7, None),  # 15
        (159.879, 1.5, (1.80518, 25.4)),
        (25.759, 0.6, None),
        (58.471, 2.77, (1.6968, 55.5)),
        (-26.477, d19, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7317581B2/table-8")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == STOP,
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


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
print(json.dumps(out))
