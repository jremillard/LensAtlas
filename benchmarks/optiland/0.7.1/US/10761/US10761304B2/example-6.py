"""US10761304B2/example-6: zoom lens, 16 elements, 72.1 to 292 mm, f/4.54 to 5.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 18

POSITIONS = {  # focal length, F-number, half field, d5, d9, d12, d18, d21, d29
    1: (72.1, 4.54, 16.79, 2.0, 5.4, 41.592, 21.578, 2.0, 38.318557),
    2: (100.0, 4.72, 11.95, 26.835, 5.1, 32.879, 20.267, 3.311, 41.008859),
    3: (292.0, 5.88, 4.13, 74.493, 4.5, 2.0, 21.578, 2.001, 61.313485),
}


def rows(d5, d9, d12, d18, d21, d29):
    """Surfaces 1 to 29: radius, thickness, (index, Abbe number)."""
    return [
        (508.9189, 3.766, (1.48749, 70.31)),  # 1
        (-429.0392, 0.2, None),
        (100.5086, 1.7, (1.6727, 32.19)),
        (64.9622, 8.695, (1.497, 81.73)),
        (2159.2215, d5, None),  # 5
        (177.6966, 1.0, (1.83481, 42.73)),
        (35.6714, 6.299, None),
        (37.8917, 2.779, (1.84666, 23.8)),
        (62.3935, d9, None),
        (-64.2559, 1.0, (1.67003, 47.14)),  # 10
        (36.7145, 3.536, (1.7552, 27.57)),
        (146.9123, d12, None),
        (109.384, 3.81, (1.8061, 40.97)),
        (-70.8019, 0.2, None),
        (42.2948, 5.265, (1.497, 81.73)),  # 15
        (-53.8261, 1.0, (1.85026, 32.35)),
        (161.9717, 1.485, None),
        (INF, d18, None),  # 18: stop
        (106.0675, 4.532, (1.5168, 63.88)),
        (-28.5067, 1.0, (1.801, 34.92)),  # 20
        (-53.2383, d21, None),
        (-126.6137, 1.0, (1.90366, 31.27)),
        (60.3618, 10.455, None),
        (-323.447, 4.054, (1.68893, 31.16)),
        (-33.141, 16.327, None),  # 25
        (-24.374, 1.0, (1.7725, 49.62)),
        (-200.9248, 0.2, None),
        (79.6785, 3.126, (1.71736, 29.57)),
        (-428.7833, d29, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10761304B2/example-6")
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
