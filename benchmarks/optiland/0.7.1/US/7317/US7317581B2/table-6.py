"""US7317581B2/table-6: zoom lens, 10 elements, 10.58 to 17.7 mm, f/3.6 to 4.8. Optiland 0.7.1.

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
    1: (10.58, 3.6, 17.52, 38.49143),
    2: (14.0, 4.2, 10.12, 45.367582),
    3: (17.7, 4.8, 5.34, 52.79564),
}


def rows(d9, d19):
    """Surfaces 1 to 19: radius, thickness, (index, Abbe number)."""
    return [
        (92.075, 1.7, (1.72916, 54.7)),  # 1
        (19.511, 9.59, None),
        (29.664, 1.5, (1.7725, 49.6)),
        (15.517, 6.17, None),
        (-80.325, 1.5, (1.804, 46.6)),  # 5
        (21.114, 0.84, None),
        (20.228, 9.03, (1.69895, 30.1)),
        (-15.0, 1.29, (1.804, 46.6)),
        (-133.567, d9, None),
        (INF, 1.2, None),  # 10: stop
        (66.007, 2.45, (1.65128, 38.3)),
        (-140.781, 0.1, None),
        (24.278, 4.48, (1.497, 81.6)),
        (-15.358, 6.54, (1.883, 40.8)),
        (-37.011, 2.66, None),  # 15
        (153.531, 1.5, (1.80518, 25.4)),
        (24.038, 0.6, None),
        (52.705, 2.77, (1.6968, 55.5)),
        (-26.623, d19, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7317581B2/table-6")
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
