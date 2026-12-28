"""US10338360B2/table-10: zoom lens, 16 elements, 56.487 to 289.281 mm, f/4.12 to 5.75. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 19

POSITIONS = {  # focal length, F-number, half field, d7, d13, d25, d29
    1: (56.487, 4.12, 14.5, 2.392, 37.25, 3.01, 52.030444),
    2: (100.026, 4.3, 8.0, 38.962, 20.522, 6.957, 51.135002),
    3: (289.281, 5.75, 2.8, 86.683, 3.0, 3.302, 67.830885),
}


def rows(d7, d13, d25, d29):
    """Surfaces 1 to 29: radius, thickness, (index, Abbe number)."""
    return [
        (90.731, 5.94, (1.51633, 64.14)),  # 1
        (835.644, 0.2, None),
        (93.441, 5.9, (1.497, 81.55)),
        (264.691, 0.834, None),
        (231.354, 1.7, (1.7859, 44.2)),  # 5
        (52.84, 8.27, (1.48749, 70.24)),
        (557.551, d7, None),
        (511.658, 1.2, (1.7725, 49.6)),
        (19.983, 2.96, (1.84666, 23.78)),
        (50.884, 3.0, None),  # 10
        (-51.918, 2.9, (1.80518, 25.43)),
        (-24.951, 1.1, (1.9165, 31.6)),
        (-1369.725, d13, None),
        (89.562, 3.22, (1.72916, 54.68)),
        (-92.318, 0.2, None),  # 15
        (31.986, 4.92, (1.497, 81.55)),
        (-55.705, 1.2, (1.8061, 33.27)),
        (110.26, 2.7, None),
        (INF, 15.0, None),  # 19: stop
        (77.37, 1.1, (1.85026, 32.27)),  # 20
        (30.463, 1.242, None),
        (64.484, 4.54, (1.58913, 61.13)),
        (-75.203, 0.2, None),
        (26.635, 3.73, (1.58313, 59.37)),
        (2317.443, d25, None),  # 25
        (-169.009, 2.11, (1.78472, 25.68)),
        (-39.96, 2.028, None),
        (-34.456, 1.0, (1.6968, 55.53)),
        (31.788, d29, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10338360B2/table-10")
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
