"""US10310241B2/table-5: zoom lens, 14 elements, 56.475 to 291.112 mm, f/4.6 to 6.3. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d5, d10, d22, d26
    1: (56.475, 4.6, 14.6, 2.392, 53.667, 4.422, 52.790088),
    2: (131.498, 5.21, 6.1, 53.073, 23.179, 6.342, 60.196942),
    3: (291.112, 6.3, 2.7, 85.419, 3.0, 3.681, 80.528567),
}


def rows(d5, d10, d22, d26):
    """Surfaces 1 to 26: radius, thickness, (index, Abbe number)."""
    return [
        (61.393, 6.401, (1.51633, 64.14)),  # 1
        (902.173, 0.15, None),
        (95.93, 1.7, (1.7725, 49.6)),
        (36.721, 8.6, (1.497, 81.55)),
        (141.796, d5, None),  # 5
        (-177.869, 1.2, (1.7725, 49.6)),
        (29.098, 3.29, (1.84666, 23.78)),
        (86.418, 2.0, None),
        (-62.371, 1.1, (1.757, 47.82)),
        (-2093.121, d10, None),  # 10
        (99.539, 3.22, (1.7725, 49.6)),
        (-149.308, 0.2, None),
        (36.913, 4.92, (1.43875, 94.94)),
        (-59.665, 1.2, (1.85026, 32.27)),
        (214.161, 2.7, None),  # 15
        (INF, 14.6, None),  # 16: stop
        (53.687, 1.1, (1.8061, 33.27)),
        (31.115, 1.02, None),
        (75.699, 4.54, (1.48749, 70.24)),
        (-52.963, 0.2, None),  # 20
        (25.649, 3.73, (1.51633, 64.14)),
        (367.504, d22, None),
        (-151.738, 2.11, (1.78472, 25.68)),
        (-43.324, 1.97, None),
        (-41.608, 1.0, (1.6968, 55.53)),  # 25
        (27.738, d26, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10310241B2/table-5")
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
