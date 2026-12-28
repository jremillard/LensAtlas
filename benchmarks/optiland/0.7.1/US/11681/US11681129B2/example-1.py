"""US11681129B2/example-1: zoom lens, 8 elements, 2.9 to 6.94 mm, f/2.16 to 3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d6, d16
    1: (2.9, 2.16, 48.22, 10.94, 5.39),
    2: (4.92, 2.57, 33.37, 4.15, 7.88),
    3: (6.94, 3.0, 25.01, 1.33, 10.37),
}


def rows(d6, d16):
    """Surfaces 1 to 18: radius, thickness, (index, Abbe number)."""
    return [
        (25.72, 0.9, (1.90366, 31.3)),  # 1
        (5.046, 3.61, None),
        (-18.634, 0.6, (1.6968, 55.5)),
        (11.881, 0.41, None),
        (11.012, 2.2, (1.95906, 17.5)),  # 5
        (95.453, d6, None),
        (INF, 0.1, None),  # 7: stop
        (13.572, 2.47, (1.497, 81.5)),
        (-5.238, 0.5, (1.84666, 23.8)),
        (-9.8, 0.1, None),  # 10
        (5.872, 3.46, (1.80518, 25.4)),
        (4.44, 0.34, None),
        (8.079, 2.43, (1.59522, 67.7)),
        (-4.394, 0.15, None),
        (-3.962, 0.5, (1.9165, 31.6)),  # 15
        (-7.303, d16, None),
        (INF, 0.5, (1.52, 61.4)),
        (INF, 0.36, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11681129B2/example-1")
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
