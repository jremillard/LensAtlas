"""US7317581B2/table-2: zoom lens, 10 elements, 9.87 to 16.1 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d9, d18; F/4 is assumed, no result depends on it
    1: (9.87, 4.0, 17.25, 38.961539),
    2: (12.0, 4.0, 11.91, 43.840261),
    3: (16.1, 4.0, 5.6, 53.238341),
}


def rows(d9, d18):
    """Surfaces 1 to 18: radius, thickness, (index, Abbe number)."""
    return [
        (74.311, 1.8, (1.72916, 54.7)),  # 1: stop
        (19.319, 11.14, None),
        (48.235, 1.5, (1.83481, 42.7)),
        (15.786, 5.39, None),
        (-499.13, 1.5, (1.883, 40.8)),  # 5
        (22.64, 0.59, None),
        (20.418, 10.3, (1.71736, 29.5)),
        (-15.0, 1.5, (1.883, 40.8)),
        (-114.741, d9, None),
        (30.367, 2.5, (1.66998, 39.3)),  # 10
        (-42.308, 0.8, None),
        (-120.855, 8.71, (1.497, 81.6)),
        (-11.149, 7.0, (1.883, 40.8)),
        (-33.149, 1.3, None),
        (-262.661, 1.5, (1.80518, 25.4)),  # 15
        (29.526, 0.21, None),
        (41.766, 3.05, (1.6968, 55.5)),
        (-21.2, d18, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7317581B2/table-2")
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
