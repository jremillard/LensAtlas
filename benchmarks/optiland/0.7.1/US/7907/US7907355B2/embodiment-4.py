"""US7907355B2/embodiment-4: zoom lens, 28 elements, 7.5 to 120 mm, f/2.5 to 4.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 36

POSITIONS = {  # focal length, F-number, half field, d22, d32, d35, d57
    1: (7.5, 2.5, 36.25, 0.65, 51.23, 5.01, 7.516421),
    2: (30.0, 2.5, 10.39, 35.02, 11.07, 10.8, 7.521177),
    3: (120.0, 4.7, 2.62, 49.56, 6.43, 0.91, 7.538943),
}


def rows(d22, d32, d35, d57):
    """Surfaces 1 to 57: radius, thickness, (index, Abbe number)."""
    return [
        (144.917, 2.15, (1.72916, 54.7)),  # 1
        (38.198, 16.45, None),
        (-119.059, 1.85, (1.7725, 49.5)),
        (91.948, 0.15, None),
        (68.573, 8.09, (1.92286, 18.9)),  # 5
        (4302.8, 2.9, None),
        (-596.23, 5.53, (1.51742, 52.4)),
        (-92.067, 7.38, None),
        (-131.349, 10.07, (1.48749, 70.2)),
        (-35.656, 1.6, (1.7552, 27.5)),  # 10
        (-53.175, 2.96, None),
        (INF, 2.5, (1.51633, 64.1)),
        (INF, 5.8, (1.4165, 52.2)),
        (INF, 2.5, (1.51633, 64.1)),
        (INF, 7.11, None),  # 15
        (-192.114, 1.6, (1.71736, 29.5)),
        (52.816, 8.65, (1.497, 81.5)),
        (-152.185, 0.15, None),
        (90.067, 6.88, (1.60311, 60.6)),
        (-138.543, 0.15, None),  # 20
        (59.94, 5.35, (1.60311, 60.6)),
        (611.753, d22, None),
        (98.729, 1.0, (1.83481, 42.7)),
        (15.324, 3.28, None),
        (-38.335, 0.75, (1.83481, 42.7)),  # 25
        (70.246, 1.51, None),
        (36.479, 3.88, (1.7552, 27.5)),
        (-21.437, 0.06, None),
        (-21.266, 0.75, (1.83481, 42.7)),
        (30.678, 2.29, None),  # 30
        (33.527, 1.76, (1.71736, 29.5)),
        (1268.673, d32, None),
        (-30.664, 0.75, (1.757, 47.8)),
        (50.523, 2.35, (1.84666, 23.8)),
        (-422.602, d35, None),  # 35
        (INF, 1.5, None),  # 36: stop
        (64.652, 5.74, (1.51633, 64.1)),
        (-45.207, 0.2, None),
        (6128.545, 1.0, (1.834, 37.2)),
        (41.257, 6.98, (1.50127, 56.5)),  # 40
        (-49.211, 0.2, None),
        (66.545, 8.62, (1.50127, 56.5)),
        (-27.715, 1.0, (1.834, 37.2)),
        (-178.317, 0.13, None),
        (31.915, 5.12, (1.48749, 70.2)),  # 45
        (168.46, 29.05, None),
        (108.388, 0.8, (1.83481, 42.7)),
        (17.619, 6.67, (1.54814, 45.8)),
        (-30.067, 2.09, None),
        (-28.191, 2.21, (1.497, 81.5)),  # 50
        (-19.798, 0.8, (1.83481, 42.7)),
        (-71.571, 2.43, None),
        (107.19, 3.06, (1.54814, 45.8)),
        (-41.438, 5.0, None),
        (INF, 33.0, (1.60859, 46.4)),  # 55
        (INF, 13.2, (1.51633, 64.2)),
        (INF, d57, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7907355B2/embodiment-4")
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
    # From surface 54, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[53:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
