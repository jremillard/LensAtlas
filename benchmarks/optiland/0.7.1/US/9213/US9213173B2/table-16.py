"""US9213173B2/table-16: zoom lens, 14 elements, 92.7 to 174.6 mm, f/4.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 20

POSITIONS = {  # focal length, F-number, half field, d6, d14, d20, d25
    1: (92.7, 4.6, 17.1, 77.71, 9.61, 21.81, 77.391812),
    2: (125.0, 4.6, 12.6, 37.8, 16.46, 14.95, 84.271398),
    3: (174.6, 4.6, 8.9, 6.5, 26.26, 5.16, 94.051264),
}


def rows(d6, d14, d20, d25):
    """Surfaces 1 to 25: radius, thickness, (index, Abbe number)."""
    return [
        (-193.648, 2.0, (1.57099, 50.8)),  # 1
        (68.408, 6.07, None),
        (713.918, 2.0, (1.65412, 39.7)),
        (111.431, 0.2, None),
        (78.286, 6.15, (1.80518, 25.4)),  # 5
        (371.084, d6, None),
        (129.431, 2.0, (1.8, 29.9)),
        (52.718, 8.88, (1.60311, 60.7)),
        (-185.627, 3.99, None),
        (47.652, 7.5, (1.618, 63.4)),  # 10
        (134.624, 10.55, None),
        (64.505, 2.0, (1.7725, 49.6)),
        (26.895, 11.22, (1.497, 81.6)),
        (1101.864, d14, None),
        (-117.571, 4.11, (1.80518, 25.4)),  # 15
        (-43.018, 1.8, (1.60311, 60.7)),
        (81.085, 1.27, None),
        (-1247.411, 1.5, (1.51633, 64.1)),
        (68.875, 2.7, None),
        (INF, d20, None),  # 20: stop
        (697.984, 3.74, (1.497, 81.6)),
        (-82.282, 0.1, None),
        (80.815, 11.5, (1.60738, 56.8)),
        (-45.83, 2.0, (1.66998, 39.3)),
        (177.985, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9213173B2/table-16")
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
