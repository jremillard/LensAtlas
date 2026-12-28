"""US9696530B2/table-19: zoom lens, 15 elements, 15.3 to 45 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d7, d14, d18, d29
    1: (15.3, 2.9, 18.6, 1.4, 14.255, 3.919, 1.301081),
    2: (28.0, 2.8, 9.9, 8.589, 8.404, 2.581, 1.301391),
    3: (45.0, 2.9, 6.1, 11.46, 1.091, 7.022, 1.302546),
}


def rows(d7, d14, d18, d29):
    """Surfaces 1 to 29: radius, thickness, (index, Abbe number)."""
    return [
        (42.303, 1.0, (1.79563, 39.9)),  # 1
        (19.268, 3.781, (1.497, 81.6)),
        (48.083, 0.2, None),
        (24.523, 4.215, (1.48749, 70.2)),
        (-250.0, 4.0, None),  # 5
        (27.212, 2.592, (1.497, 81.6)),
        (402.644, d7, None),
        (-47.02, 0.8, (1.804, 46.9)),
        (11.717, 1.712, None),
        (-21.364, 0.8, (1.48749, 70.2)),  # 10
        (12.332, 1.561, (1.84666, 23.8)),
        (64.936, 0.582, None),
        (-82.104, 0.75, (1.72916, 54.7)),
        (-102.924, d14, None),
        (INF, 1.0, None),  # 15: stop
        (35.0, 2.511, (1.65011, 50.2)),
        (-10.04, 0.75, (1.80518, 25.4)),
        (-24.445, d18, None),
        (29.49, 1.216, (1.7725, 49.6)),
        (86.811, 0.25, None),  # 20
        (7.898, 2.85, (1.497, 81.6)),
        (2095.896, 0.75, (1.65844, 50.9)),
        (9.445, 5.751, None),
        (26.95, 1.85, (1.60562, 43.7)),
        (-11.864, 1.091, None),  # 25
        (-7.547, 0.8, (1.801, 35)),
        (-26.628, 8.2, None),
        (INF, 1.05, (1.51633, 64.1)),
        (INF, d29, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9696530B2/table-19")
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
