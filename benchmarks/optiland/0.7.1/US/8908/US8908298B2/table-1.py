"""US8908298B2/table-1: zoom lens, 15 elements, 15.3 to 44.1 mm, f/2.8 to 3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d5, d12, d16, d27, d31
    1: (15.3, 2.8, 18.8, 7.233, 3.676, 7.762, 6.31, 0.528702),
    2: (26.0, 3.3, 10.9, 18.248, 2.336, 2.759, 8.98, 0.529125),
    3: (44.1, 3.5, 6.4, 29.206, 1.25, 0.6, 8.509, 0.528549),
}


def rows(d5, d12, d16, d27, d31):
    """Surfaces 1 to 31: radius, thickness, (index, Abbe number)."""
    return [
        (139.291, 1.0, (1.834, 37.3)),  # 1
        (42.773, 4.465, (1.497, 81.6)),
        (-81.069, 1.561, None),
        (31.248, 3.48, (1.497, 81.6)),
        (136.645, d5, None),  # 5
        (-64.943, 0.9, (1.72916, 54.7)),
        (20.797, 0.632, None),
        (421.459, 1.0, (1.6024, 60.8)),
        (8.63, 2.222, (1.81102, 25.2)),
        (21.76, 3.826, None),  # 10
        (-14.583, 0.9, (1.6, 65.3)),
        (148.081, d12, None),
        (INF, 1.4, None),  # 13: stop
        (45.837, 2.457, (1.48788, 70.2)),
        (-8.015, 0.9, (1.70013, 54.4)),  # 15
        (-16.457, d16, None),
        (14.673, 2.714, (1.772, 49.7)),
        (-99.134, 0.1, None),
        (11.61, 3.074, (1.497, 81.6)),
        (-28.753, 1.4, (1.80486, 35.8)),  # 20
        (8.976, 0.922, None),
        (39.215, 3.675, (1.70519, 53.6)),
        (-20.425, 1.493, None),
        (-9.666, 3.809, (1.847, 23.8)),
        (-13.807, 7.487, None),  # 25
        (22.698, 2.0, (1.48749, 70.2)),
        (79.352, d27, None),
        (INF, 0.55, (1.51633, 64.1)),
        (INF, 2.02, None),
        (INF, 0.5, (1.51633, 64.1)),  # 30
        (INF, d31, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8908298B2/table-1")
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
