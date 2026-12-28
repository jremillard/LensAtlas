"""US9645367B2/table-4: zoom lens, 18 elements, 153.69 to 439 mm, f/4.6 to 5.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 17

POSITIONS = {  # focal length, F-number, half field, d6, d9, d17, d26, d33
    1: (153.69, 4.6, 7.9, 17.258, 47.792, 27.613, 28.616, 56.921216),
    2: (259.97, 5.1, 4.7, 78.372, 25.201, 22.563, 18.291, 72.296525),
    3: (439.0, 5.8, 2.8, 126.698, 3.5, 10.176, 1.9, 101.075831),
}


def rows(d6, d9, d17, d26, d33):
    """Surfaces 1 to 33: radius, thickness, (index, Abbe number)."""
    return [
        (310.39, 2.95, (1.834, 37.2)),  # 1
        (145.172, 0.57, None),
        (160.068, 8.076, (1.53775, 74.7)),
        (-8439.222, 0.1, None),
        (142.551, 9.427, (1.43875, 95)),  # 5
        (-901.412, d6, None),
        (101.125, 4.275, (1.71736, 29.5)),
        (-9247.192, 1.5, (1.7432, 49.3)),
        (56.027, d9, None),
        (62.448, 4.191, (1.51633, 64.1)),  # 10
        (388.506, 6.738, None),
        (-88.865, 1.45, (1.8061, 40.9)),
        (153.831, 1.0, None),
        (55.341, 6.499, (1.62004, 36.3)),
        (-72.95, 1.45, (1.72, 50.2)),  # 15
        (105.744, 4.6, None),
        (INF, d17, None),  # 17: stop
        (220.617, 2.96, (1.71736, 29.5)),
        (89.322, 0.945, None),
        (175.328, 5.882, (1.618, 63.4)),  # 20
        (-71.346, 1.188, None),
        (267.876, 7.104, (1.58913, 61.2)),
        (-41.261, 1.4, (1.7495, 35.3)),
        (-960.443, 1.512, None),
        (75.092, 5.76, (1.65844, 50.9)),  # 25
        (-284.531, d26, None),
        (84.984, 1.35, (1.83481, 42.7)),
        (45.254, 2.819, None),
        (-826.005, 4.32, (1.74, 28.3)),
        (-45.833, 2.699, (1.53775, 74.7)),  # 30
        (-111.51, 10.07, None),
        (-54.637, 1.34, (1.804, 46.6)),
        (276.354, d33, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9645367B2/table-4")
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
