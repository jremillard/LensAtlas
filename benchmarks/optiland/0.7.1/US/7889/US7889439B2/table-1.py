"""US7889439B2/table-1: zoom lens, 14 elements, 30 to 107.09 mm, f/4.14 to 5.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d5, d12, d25, d31
    1: (30.0001, 4.14, 15.945, 1.9728, 9.7735, 16.6581, 0.500721),
    2: (65.5002, 4.85, 7.12, 19.9502, 5.1106, 22.6196, 0.498556),
    3: (107.0904, 5.75, 4.395, 25.5252, 1.6047, 30.2744, 0.493428),
}


def rows(d5, d12, d25, d31):
    """Surfaces 1 to 31: radius, thickness, (index, Abbe number)."""
    return [
        (280.8182, 0.95, (1.834, 37.16)),  # 1
        (51.9013, 3.0, (1.49782, 82.52)),
        (-69.7458, 4.2, None),
        (39.2708, 2.35, (1.49782, 82.52)),
        (-1873.4179, d5, None),  # 5
        (-150.2667, 0.8, (1.6968, 55.53)),
        (30.0997, 0.85, None),
        (-29.0467, 0.8, (1.6968, 55.53)),
        (18.3923, 2.2, (1.84666, 23.78)),
        (-166.9992, 1.0, None),  # 10
        (-20.5558, 0.8, (1.72916, 54.68)),
        (4007.8031, d12, None),
        (INF, 0.5, None),  # 13: stop
        (75.9842, 2.15, (1.60311, 60.64)),
        (-23.7528, 0.1, None),  # 15
        (20.7865, 3.3, (1.49782, 82.52)),
        (-15.5285, 0.8, (1.80384, 33.89)),
        (77.118, 0.1, None),
        (13.9597, 2.7, (1.603, 65.44)),
        (-83.0727, 8.55, None),  # 20
        (-29.0384, 0.8, (1.744, 44.79)),
        (6.7551, 3.75, (1.61293, 37)),
        (-16.0409, 0.85, None),
        (-8.2498, 1.15, (1.788, 47.37)),
        (-13.8878, d25, None),  # 25
        (INF, 1.0, (1.5168, 64.12)),
        (INF, 1.5, None),
        (INF, 1.87, (1.5168, 64.12)),
        (INF, 0.4, None),
        (INF, 0.7, (1.5168, 64.12)),  # 30
        (INF, d31, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7889439B2/table-1")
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
