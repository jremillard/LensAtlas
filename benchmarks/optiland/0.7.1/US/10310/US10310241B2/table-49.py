"""US10310241B2/table-49: zoom lens, 15 elements, 25.034 to 380 mm, f/4 to 4.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 19

POSITIONS = {  # focal length, F-number, half field, d7, d13, d16, d31
    1: (25.034, 4.0, 13.1, 4.5, 117.197, 61.701, 16.49919),
    2: (100.0, 4.0, 3.1, 114.035, 16.314, 53.049, 16.499127),
    3: (380.0, 4.75, 0.8, 154.368, 26.113, 2.916, 16.499622),
}


def rows(d7, d13, d16, d31):
    """Surfaces 1 to 31: radius, thickness, (index, Abbe number)."""
    return [
        (138.399, 10.386, (1.59522, 67.73)),  # 1
        (1728.931, 0.2, None),
        (367.501, 2.65, (1.788, 47.37)),
        (89.949, 13.16, (1.497, 81.55)),
        (627.536, 0.2, None),  # 5
        (131.406, 8.105, (1.43875, 94.94)),
        (327.171, d7, None),
        (-214.076, 2.0, (1.83481, 42.72)),
        (90.051, 1.231, None),
        (100.764, 5.606, (1.84666, 23.78)),  # 10
        (-485.371, 2.209, None),
        (-248.972, 2.0, (1.58267, 46.42)),
        (126.794, d13, None),
        (-103.184, 1.2, (1.6968, 55.46)),
        (23.318, 3.29, (1.85026, 32.27)),  # 15
        (52.303, d16, None),
        (INF, 1.0, (1.5168, 64.2)),
        (INF, 0.9, None),
        (INF, 2.5, None),  # 19: stop
        (46.542, 4.834, (1.59522, 67.73)),  # 20
        (-58.878, 1.964, None),
        (45.58, 5.202, (1.43875, 94.94)),
        (-35.837, 1.8, (1.8044, 39.58)),
        (268.315, 40.0, None),
        (26.755, 1.8, (1.883, 40.76)),  # 25
        (15.507, 4.982, (1.48749, 70.24)),
        (20.474, 0.15, None),
        (47.144, 2.939, (1.84666, 23.78)),
        (146.953, 5.0, None),
        (INF, 3.5, (1.5168, 64.2)),  # 30
        (INF, d31, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10310241B2/table-49")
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
