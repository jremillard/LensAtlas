"""US7903343B2/example-4: zoom lens, 7 elements, 26.25 to 8.75 mm, f/6.16. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1

POSITIONS = {  # focal length, F-number, half field, d1, d4, d9, d10, d13
    1: (26.25, 6.16, 22.0, 21.8, 26.66, 8.05, 3.75, -5.922816),
    2: (8.75, 6.16, 33.0, 16.6, 0.7, 13.32, 36.81, -18.289283),
}

CONICS = {8: -7.0, 9: -7.0}  # by surface


def rows(d1, d4, d9, d10, d13):
    """Surfaces 1 to 13: radius, thickness, (index, Abbe number)."""
    return [
        (INF, d1, None),  # 1: stop
        (298.473, 1.3, (1.80518, 25.3)),
        (36.0, 6.4, (1.6223, 53.1)),
        (-30.5, d4, None),
        (48.566, 1.7, (1.80518, 25.3)),  # 5
        (25.0, 9.8, (1.62041, 60.1)),
        (-80.0, 0.3, None),
        (50.0, 4.7, (1.6935, 53.4)),
        (-91.1, d9, None),
        (INF, d10, None),  # 10
        (-31.44, 3.9, (1.80384, 33.9)),
        (-16.0, 1.2, (1.62041, 60.1)),
        (31.44, d13, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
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
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
for position, (focal, f_number, angle, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
