"""US8582212B2/example-1-2: zoom lens, 13 elements, 40.8 to 147.004 mm, f/4.08 to 5.91. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d3, d8, d20, d24
    1: (40.8, 4.08, 15.395, 1.2, 15.853, 9.224, 19.513),
    2: (77.523, 4.56, None, 33.64, 6.439, 9.389, 25.195),
    3: (147.004, 5.91, None, 54.683, 2.1, 2.516, 45.993),
}


def rows(d3, d8, d20, d24):
    """Surfaces 1 to 26: radius, thickness, (index, Abbe number)."""
    return [
        (88.502, 5.1, (1.51633, 64.14)),  # 1
        (-69.916, 2.1, (1.80518, 25.42)),
        (-130.441, d3, None),
        (89.512, 1.5, (1.72916, 54.68)),
        (15.466, 2.65, (1.8081, 22.76)),  # 5
        (30.504, 2.01, None),
        (-30.352, 1.02, (1.7725, 49.6)),
        (-327.681, d8, None),
        (INF, 1.0, None),  # 9: stop
        (34.76, 2.468, (1.497, 81.54)),  # 10
        (-83.968, 0.2, None),
        (23.409, 3.514, (1.48749, 70.23)),
        (-38.261, 1.15, (1.90366, 31.32)),
        (197.372, 12.654, None),
        (-94.069, 0.98, (1.72342, 37.95)),  # 15
        (24.369, 1.644, None),
        (61.32, 2.598, (1.60311, 60.64)),
        (-39.599, 0.2, None),
        (26.2, 2.689, (1.7725, 49.6)),
        (-284.03, d20, None),  # 20
        (-40.239, 1.68, (1.6727, 32.1)),
        (-24.829, 5.0, None),
        (-22.056, 1.0, (1.741, 52.64)),
        (153.489, d24, None),
        (INF, 4.0, (1.51633, 64.14)),  # 25
        (INF, 0.8, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8582212B2/example-1-2")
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
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    # From surface 24, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[23:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
