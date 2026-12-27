"""US11480776B2/example-1: zoom lens, 13 elements, 8.1 to 15.01 mm, f/4.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, d8, d18, d25
    1: (8.1, 4.1, 30.21, 6.14, 11.78),
    2: (12.51, 4.1, 10.77, 4.56, 20.27),
    3: (15.01, 4.1, 4.99, 4.41, 24.66),
}


def rows(d8, d18, d25):
    """Surfaces 1 to 25: radius, thickness, (index, Abbe number)."""
    return [
        (69.116, 2.5, (1.76385, 48.5)),  # 1
        (14.876, 16.64, None),
        (-92.951, 1.35, (1.53775, 74.7)),
        (25.72, 5.46, None),
        (-62.493, 1.2, (1.883, 40.8)),  # 5
        (49.394, 0.24, None),
        (32.654, 5.53, (1.85025, 30.1)),
        (-67.052, d8, None),
        (INF, 1.0, None),
        (60.17, 2.1, (1.48749, 70.2)),  # 10
        (-179.76, 0.2, None),
        (18.726, 1.0, (1.95375, 32.3)),
        (12.14, 4.15, (1.51742, 52.4)),
        (112.245, 2.5, None),
        (INF, 7.69, None),  # 15: stop
        (202.105, 0.9, (1.673, 38.3)),
        (13.616, 5.39, (1.76385, 48.5)),
        (-483.548, d18, None),
        (40.721, 5.2, (1.437, 95.1)),
        (-55.177, 0.3, None),  # 20
        (104.194, 7.53, (1.437, 95.1)),
        (-17.208, 1.2, (1.883, 40.8)),
        (-33.706, 2.13, None),
        (-19.687, 1.4, (2.001, 29.1)),
        (-27.835, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US11480776B2/example-1")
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
