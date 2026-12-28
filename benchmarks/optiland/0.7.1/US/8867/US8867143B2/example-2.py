"""US8867143B2/example-2: zoom lens, 22 elements, 72.14 to 193.38 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 17

POSITIONS = {  # focal length, F-number, half field, d6, d13, d16
    1: (72.14, 4.0, 16.69, 3.97, 28.89, 15.74),
    2: (130.58, 4.0, 9.41, 32.75, 15.38, 0.48),
    3: (193.38, 4.0, 6.38, 43.98, 1.07, 3.56),
}


def rows(d6, d13, d16):
    """Surfaces 1 to 40: radius, thickness, (index, Abbe number)."""
    return [
        (142.116, 2.1, (1.72047, 34.7)),  # 1
        (75.448, 0.5, None),
        (75.024, 10.0, (1.43387, 95.1)),
        (-258.928, 0.15, None),
        (59.745, 7.3, (1.43387, 95.1)),  # 5
        (350.491, d6, None),
        (494.288, 1.2, (1.804, 46.6)),
        (32.35, 4.0, None),
        (1145.599, 1.25, (1.497, 81.5)),
        (28.377, 4.77, (1.80518, 25.4)),  # 10
        (222.399, 2.5, None),
        (-49.976, 1.25, (1.801, 35)),
        (-366.162, d13, None),
        (155.236, 4.9, (1.6968, 55.5)),
        (-28.249, 1.4, (1.83481, 42.7)),  # 15
        (-65.951, d16, None),
        (INF, 1.4, None),  # 17: stop
        (127.375, 3.57, (1.6727, 32.1)),
        (-76.515, 0.2, None),
        (31.655, 3.8, (1.6968, 55.5)),  # 20
        (85.018, 2.24, None),
        (-111.684, 1.6, (1.80518, 25.4)),
        (26.296, 5.04, (1.59282, 68.6)),
        (-75.11, 0.81, None),
        (467.939, 1.37, (1.84666, 23.9)),  # 25
        (29.607, 2.86, None),
        (-61.646, 1.08, (1.6223, 53.2)),
        (24.917, 4.32, (1.80809, 22.8)),
        (-100.428, 16.61, None),
        (160.401, 2.5, (1.76182, 26.5)),  # 30
        (106.675, 15.28, None),
        (-142.61, 3.08, (1.80518, 25.4)),
        (-42.788, 0.5, None),
        (59.299, 6.42, (1.51742, 52.4)),
        (-37.718, 1.5, (2.00069, 25.5)),  # 35
        (-114.687, 1.44, None),
        (-83.271, 1.5, (1.834, 37.2)),
        (56.799, 3.29, None),
        (43.514, 3.54, (1.883, 40.8)),
        (96.86, 39.96, None),  # 40
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8867143B2/example-2")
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
