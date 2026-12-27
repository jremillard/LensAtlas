"""US7903343B2/example-4: zoom lens, 7 elements, 26.25 to 8.75 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9  # not given in the patent

POSITIONS = {  # focal length, F-number, d3, d8, d9, d12; F/4 is assumed, no result depends on it
    1: (26.25, 4.0, 26.66, 8.05, 3.75, -5.922816),
    2: (8.75, 4.0, 0.7, 13.32, 36.81, -18.289283),
}

CONICS = {7: -6.0, 8: -6.0}  # by surface


def rows(d3, d8, d9, d12):
    """Surfaces 1 to 12: radius, thickness, (index, Abbe number)."""
    return [
        (298.473, 1.3, (1.80518, 25.3)),  # 1
        (36.0, 6.4, (1.6223, 53.1)),
        (-30.5, d3, None),
        (48.566, 1.7, (1.80518, 25.3)),
        (25.0, 9.8, (1.62041, 60.1)),  # 5
        (-80.0, 0.3, None),
        (50.0, 4.7, (1.6935, 53.4)),
        (-91.1, d8, None),
        (INF, d9, None),  # 9: stop
        (-31.44, 3.9, (1.80384, 33.9)),  # 10
        (-16.0, 1.2, (1.62041, 60.1)),
        (31.44, d12, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7903343B2/example-4")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        if i in CONICS:
            extra = {"conic": CONICS[i]}
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == STOP,
            **extra,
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
