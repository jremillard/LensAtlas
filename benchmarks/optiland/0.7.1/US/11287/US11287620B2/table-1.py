"""US11287620B2/table-1: zoom lens, 22 elements, 72.08 to 291.3 mm, f/4.6 to 5.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 18

POSITIONS = {  # focal length, F-number, half field, d5, d17, d23, d33, d40, d42
    1: (72.08, 4.6, 16.7, 2.95, 21.941, 4.659, 25.146, 38.453, 0.998465),
    2: (135.0, 5.1, 8.9, 29.38, 13.751, 12.849, 16.957, 46.644, 0.995811),
    3: (291.3, 5.8, 4.2, 49.564, 2.0, 24.598, 5.208, 58.394, 1.002073),
}


def rows(d5, d17, d23, d33, d40, d42):
    """Surfaces 1 to 42: radius, thickness, (index, Abbe number)."""
    return [
        (109.489, 4.05, (1.48749, 70.2)),  # 1
        (1346.163, 0.2, None),
        (84.45, 1.95, (1.738, 32.3)),
        (49.769, 9.02, (1.497, 81.6)),
        (1342.515, d5, None),  # 5
        (124.201, 4.0, (1.6516, 58.5)),
        (-186.275, 1.34, (1.53775, 74.7)),
        (362.228, 3.0, None),
        (-257.022, 1.0, (1.6516, 58.5)),
        (22.616, 1.4, None),  # 10
        (22.808, 2.6, (1.80518, 25.4)),
        (37.531, 16.46, None),
        (-154.978, 1.0, (1.95375, 32.3)),
        (96.03, 2.0, None),
        (-95.527, 1.2, (1.804, 46.5)),  # 15
        (37.706, 2.4, (1.8081, 22.8)),
        (251.929, d17, None),
        (INF, 2.0, None),  # 18: stop
        (62.42, 3.93, (1.804, 46.5)),
        (-78.827, 0.2, None),  # 20
        (45.402, 5.26, (1.59522, 67.7)),
        (-41.935, 1.2, (2.00069, 25.5)),
        (-321.928, d23, None),
        (-93.217, 1.0, (1.90366, 31.3)),
        (99.821, 1.28, None),  # 25
        (66.813, 3.04, (1.5941, 60.5)),
        (-177.06, 0.2, None),
        (58.506, 3.0, (1.804, 46.5)),
        (-271.111, 2.0, None),
        (-315.044, 1.8, (1.80518, 25.4)),  # 30
        (-48.174, 1.2, None),
        (-45.134, 0.95, (1.7725, 49.6)),
        (45.832, d33, None),
        (92.685, 6.56, (1.60342, 38)),
        (-22.387, 1.2, (1.91082, 35.2)),  # 35
        (-58.706, 6.561, None),
        (-26.52, 1.15, (1.83481, 42.7)),
        (-100.411, 0.2, None),
        (346.562, 3.9, (1.64769, 33.8)),
        (-52.47, d40, None),  # 40
        (INF, 1.5, (1.51633, 64.1)),
        (INF, d42, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11287620B2/table-1")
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
    # From surface 40, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[39:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
