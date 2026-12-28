"""US10338360B2/table-22: zoom lens, 14 elements, 56.5 to 291.183 mm, f/4.6 to 6.58. Optiland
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

POSITIONS = {  # focal length, F-number, half field, d5, d10, d16, d22, d26
    1: (56.5, 4.6, 14.5, 6.36, 35.327, 15.053, 3.182, 51.995873),
    2: (121.921, 5.58, 6.6, 45.954, 20.675, 13.327, 3.572, 67.98569),
    3: (291.183, 6.58, 2.7, 77.877, 3.0, 17.0505, 3.3, 82.221241),
}


def rows(d5, d10, d16, d22, d26):
    """Surfaces 1 to 26: radius, thickness, (index, Abbe number)."""
    return [
        (66.185, 5.94, (1.51633, 64.14)),  # 1
        (1830.88, 0.15, None),
        (115.982, 1.7, (1.7859, 44.2)),
        (40.698, 8.27, (1.48749, 70.24)),
        (518.618, d5, None),  # 5
        (-258.147, 1.2, (1.79952, 42.2)),
        (18.696, 2.96, (1.84666, 23.78)),
        (66.301, 2.101, None),
        (-43.026, 1.1, (1.804, 46.58)),
        (-1304.849, d10, None),  # 10
        (84.443, 3.22, (1.72916, 54.68)),
        (-105.929, 0.2, None),
        (29.495, 4.92, (1.497, 81.55)),
        (-62.708, 1.2, (1.8061, 33.27)),
        (95.293, 2.7, None),  # 15
        (INF, d16, None),  # 16: stop
        (94.317, 1.1, (1.8061, 33.27)),
        (28.435, 1.242, None),
        (59.789, 4.54, (1.58913, 61.13)),
        (-57.035, 0.2, None),  # 20
        (23.908, 3.73, (1.58313, 59.37)),
        (146.952, d22, None),
        (-174.932, 2.11, (1.78472, 25.68)),
        (-43.449, 1.978, None),
        (-39.978, 1.0, (1.6968, 55.53)),  # 25
        (32.076, d26, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10338360B2/table-22")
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
