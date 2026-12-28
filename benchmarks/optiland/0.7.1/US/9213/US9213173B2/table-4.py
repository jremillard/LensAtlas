"""US9213173B2/table-4: zoom lens, 14 elements, 82.4 to 156 mm, f/4.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d6, d14, d20, d26
    1: (82.4, 4.6, 19.0, 63.11, 4.98, 37.8, 101.70656),
    2: (105.0, 4.6, 14.9, 36.52, 11.73, 31.04, 108.472493),
    3: (156.0, 4.6, 10.1, 7.05, 25.98, 16.8, 122.706154),
}


def rows(d6, d14, d20, d26):
    """Surfaces 1 to 26: radius, thickness, (index, Abbe number)."""
    return [
        (85.753, 2.5, (1.72916, 54.7)),  # 1
        (45.01, 10.0, None),
        (-405.844, 2.5, (1.62041, 60.3)),
        (138.488, 1.59, None),
        (60.732, 5.88, (1.80518, 25.4)),  # 5
        (96.533, d6, None),
        (229.041, 6.2, (1.804, 46.6)),
        (-65.056, 2.0, (1.80518, 25.5)),
        (-200.941, 0.1, None),
        (67.27, 4.5, (1.72916, 54.7)),  # 10
        (184.148, 0.32, None),
        (111.019, 2.0, (1.51742, 52.4)),
        (22.407, 11.3, (1.497, 81.6)),
        (108.055, d14, None),
        (INF, 2.4, None),  # 15: stop
        (-81.228, 4.4, (1.8044, 39.6)),
        (-39.629, 2.0, (1.60311, 60.7)),
        (52.451, 1.5, None),
        (49.0, 4.0, (1.78472, 25.7)),
        (60.648, d20, None),  # 20
        (-217.12, 4.7, (1.497, 81.6)),
        (-54.83, 0.1, None),
        (78.887, 6.56, (1.48749, 70.2)),
        (-59.564, 0.22, None),
        (-58.995, 2.0, (1.8044, 39.6)),  # 25
        (-298.804, d26, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9213173B2/table-4")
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
