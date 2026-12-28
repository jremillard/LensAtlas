"""US10761304B2/example-5: zoom lens, 16 elements, 72.1 to 292 mm, f/4.57 to 5.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 18

POSITIONS = {  # focal length, F-number, half field, d5, d12, d18, d22, d26, d30
    1: (72.1, 4.57, 16.82, 2.0, 42.573, 24.947, 2.0, 17.243, 38.316362),
    2: (100.0, 4.79, 11.98, 25.563, 33.49, 23.743, 3.203, 17.537, 41.662089),
    3: (292.0, 5.88, 4.13, 73.573, 2.0, 24.947, 2.0, 19.544, 60.015877),
}


def rows(d5, d12, d18, d22, d26, d30):
    """Surfaces 1 to 30: radius, thickness, (index, Abbe number)."""
    return [
        (410.0484, 3.688, (1.48749, 70.31)),  # 1
        (-563.1103, 0.2, None),
        (102.5753, 1.7, (1.6727, 32.19)),
        (66.0707, 7.494, (1.497, 81.73)),
        (15350.026, d5, None),  # 5
        (139.4435, 1.0, (1.8061, 40.97)),
        (35.1229, 7.231, None),
        (37.6103, 2.601, (1.84666, 23.8)),
        (56.2791, 4.573, None),
        (-62.1771, 1.0, (1.7, 48.11)),  # 10
        (45.7876, 3.019, (1.84666, 23.8)),
        (152.3777, d12, None),
        (118.3464, 3.864, (1.79952, 42.09)),
        (-66.5127, 0.2, None),
        (41.1734, 5.431, (1.497, 81.73)),  # 15
        (-51.3614, 1.0, (1.85026, 32.35)),
        (129.2055, 1.61, None),
        (INF, d18, None),  # 18: stop
        (79.6726, 4.263, (1.5168, 63.88)),
        (-41.5025, 1.192, None),  # 20
        (-36.1506, 1.0, (1.801, 34.92)),
        (-57.7482, d22, None),
        (360.1366, 1.0, (1.90366, 31.27)),
        (48.3936, 6.817, None),
        (-37.2103, 2.515, (1.80518, 25.45)),  # 25
        (-27.2408, d26, None),
        (-22.171, 1.0, (1.804, 46.6)),
        (-62.344, 0.2, None),
        (129.8338, 3.64, (1.71736, 29.57)),
        (-94.8486, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10761304B2/example-5")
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
