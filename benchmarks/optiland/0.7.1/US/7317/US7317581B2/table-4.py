"""US7317581B2/table-4: zoom lens, 10 elements, 10.04 to 16.55 mm, f/3.6 to 4.8. Optiland 0.7.1.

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
    1: (10.04, 3.6, 18.13, 38.934518),
    2: (14.0, 4.3, 9.79, 47.293269),
    3: (16.55, 4.8, 6.53, 52.679429),
}


def rows(d9, d19):
    """Surfaces 1 to 19: radius, thickness, (index, Abbe number)."""
    return [
        (76.61, 1.7, (1.72916, 54.7)),  # 1
        (20.208, 5.85, None),
        (33.584, 1.5, (1.83481, 42.7)),
        (15.131, 8.01, None),
        (-2342.039, 1.5, (1.804, 46.6)),  # 5
        (20.269, 0.46, None),
        (18.599, 13.34, (1.69895, 30.1)),
        (-15.0, 1.22, (1.804, 46.6)),
        (299.613, d9, None),
        (INF, 1.2, None),  # 10: stop
        (47.277, 2.45, (1.66998, 39.3)),
        (-67.303, 0.1, None),
        (39.712, 4.48, (1.497, 81.6)),
        (-14.12, 6.54, (1.883, 40.8)),
        (-37.05, 1.72, None),  # 15
        (-513.777, 1.5, (1.80518, 25.4)),
        (29.601, 0.6, None),
        (72.884, 2.77, (1.6968, 55.5)),
        (-22.139, d19, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7317581B2/table-4")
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
