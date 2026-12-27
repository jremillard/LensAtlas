"""US8339713B2/example-5: zoom lens, 19 elements, 56.5 to 293.99 mm, f/4.5 to 5.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 22

POSITIONS = {  # focal length, F-number, half field, d5, d14, d24, d29, d35
    1: (56.5, 4.5, 14.67, 2.97, 43.61, 2.9, 13.6, 42.043596),
    2: (132.0, 5.13, None, 47.15, 31.81, 1.17, 7.0, 62.202832),
    3: (293.99, 5.88, None, 57.61, 1.1, 1.0, 10.12, 90.171598),
}


def rows(d5, d14, d24, d29, d35):
    """Surfaces 1 to 35: radius, thickness, (index, Abbe number)."""
    return [
        (164.0915, 4.0, (1.58913, 61.13)),  # 1
        (-638.686, 0.2, None),
        (94.8774, 1.6, (1.80518, 25.42)),
        (64.8456, 5.63, (1.49782, 82.56)),
        (516.7029, d5, None),  # 5
        (-330.2957, 1.2, (1.744, 44.79)),
        (29.7015, 2.86, None),
        (31.7988, 2.85, (1.84666, 23.78)),
        (61.3115, 4.64, None),
        (-86.2506, 2.69, (1.9503, 29.37)),  # 10
        (-38.7665, 1.2, (1.62041, 60.32)),
        (-204.569, 1.43, None),
        (-54.3223, 1.2, (1.744, 44.79)),
        (-1429.453, d14, None),
        (91.9069, 2.94, (1.6968, 55.53)),  # 15
        (-192.3532, 0.2, None),
        (64.9048, 2.64, (1.58913, 61.16)),
        (385.2001, 0.2, None),
        (41.6613, 5.4, (1.49782, 82.56)),
        (-54.4396, 1.2, (1.8044, 39.58)),  # 20
        (71.3743, 1.42, None),
        (INF, 10.44, None),  # 22: stop
        (-167.2881, 1.59, (1.58913, 61.16)),
        (-113.9496, d24, None),
        (-1216.0789, 1.2, (1.744, 44.79)),  # 25
        (31.1523, 5.72, (1.5098, 68.08)),
        (-58.8789, 0.2, None),
        (84.51, 2.98, (1.62041, 60.32)),
        (-131.5135, d29, None),
        (784.2672, 1.2, (1.80217, 43.78)),  # 30
        (34.0761, 1.9, None),
        (33.1208, 4.61, (1.62004, 36.26)),
        (-33.2986, 2.94, None),
        (-28.7135, 1.2, (1.7725, 49.6)),
        (118.6789, d35, None),  # 35
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8339713B2/example-5")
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
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
