"""US10310241B2/table-25: zoom lens, 16 elements, 54.95 to 291.09 mm, f/4 to 5.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 19

POSITIONS = {  # focal length, F-number, half field, d5, d8, d13, d25, d29
    1: (54.95, 4.0, 15.1, 2.0, 2.452, 51.451, 5.02, 52.81788),
    2: (139.85, 4.86, 5.7, 26.455, 15.849, 22.194, 6.361, 67.337312),
    3: (291.09, 5.85, 2.8, 51.24, 15.519, 3.0, 4.102, 89.127519),
}


def rows(d5, d8, d13, d25, d29):
    """Surfaces 1 to 29: radius, thickness, (index, Abbe number)."""
    return [
        (69.128, 6.401, (1.51633, 64.14)),  # 1
        (525.186, 0.15, None),
        (100.847, 1.7, (1.79952, 42.22)),
        (43.884, 7.527, (1.48749, 70.24)),
        (321.688, d5, None),  # 5
        (107.759, 1.7, (1.744, 44.79)),
        (51.867, 4.85, (1.48749, 70.24)),
        (-615.486, d8, None),
        (-175.204, 1.2, (1.7725, 49.6)),
        (22.413, 3.29, (1.84666, 23.78)),  # 10
        (64.808, 2.0, None),
        (-52.204, 1.1, (1.7725, 49.6)),
        (552.401, d13, None),
        (62.895, 3.22, (1.7725, 49.6)),
        (-218.483, 5.0, None),  # 15
        (36.531, 4.92, (1.497, 81.55)),
        (-57.196, 1.2, (1.85026, 32.27)),
        (82.066, 2.7, None),
        (INF, 14.387, None),  # 19: stop
        (84.372, 1.1, (1.834, 37.34)),  # 20
        (37.252, 1.02, None),
        (195.08, 4.54, (1.59522, 67.73)),
        (-49.305, 0.2, None),
        (28.817, 3.73, (1.618, 63.33)),
        (294.452, d25, None),  # 25
        (-132.364, 2.11, (1.78472, 25.68)),
        (-43.004, 1.97, None),
        (-40.156, 1.0, (1.6968, 55.53)),
        (39.612, d29, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10310241B2/table-25")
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
