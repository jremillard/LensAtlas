"""US10310241B2/table-45: zoom lens, 13 elements, 55.319 to 222.785 mm, f/4.1 to 6.35. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d5, d10, d23
    1: (55.319, 4.1, 14.9, 4.4, 39.945, 40.22688),
    2: (99.962, 4.6, 8.1, 32.812, 24.312, 48.455416),
    3: (222.785, 6.35, 3.6, 48.147, 2.0, 77.772841),
}


def rows(d5, d10, d23):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (85.329, 4.529, (1.7725, 49.6)),  # 1
        (983.202, 0.15, None),
        (107.046, 1.7, (1.72047, 34.71)),
        (41.69, 6.874, (1.497, 81.55)),
        (156.582, d5, None),  # 5
        (-541.0, 1.2, (1.788, 47.37)),
        (24.16, 4.2, (1.84666, 23.78)),
        (75.055, 2.806, None),
        (-55.52, 1.5, (1.816, 46.62)),
        (551.971, d10, None),  # 10
        (INF, 1.7, None),  # 11: stop
        (109.153, 4.056, (1.618, 63.33)),
        (-64.888, 0.1, None),
        (23.204, 6.106, (1.497, 81.55)),
        (-44.037, 1.2, (1.85026, 32.27)),  # 15
        (58.912, 16.952, None),
        (75.831, 3.45, (1.834, 37.16)),
        (-27.995, 1.2, (1.61772, 49.81)),
        (-71.414, 9.369, None),
        (-21.513, 1.5, (1.883, 40.76)),  # 20
        (59.394, 0.2, None),
        (51.421, 2.633, (1.60562, 43.7)),
        (-50.348, d23, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10310241B2/table-45")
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
