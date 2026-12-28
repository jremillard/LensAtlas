"""US8913328B2/table-16: zoom lens, 16 elements, 15.41 to 43.65 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 18

POSITIONS = {  # focal length, F-number, half field, d5, d7, d12, d18, d33
    1: (15.41, 2.9, 17.6, 6.22, 1.12, 10.53, 7.23, 0.5372),
    2: (26.0, 2.9, 10.2, 4.42, 12.64, 7.11, 1.0, 0.531425),
    3: (43.65, 2.9, 6.0, 4.06, 18.57, 1.5, 1.05, 0.527114),
}


def rows(d5, d7, d12, d18, d33):
    """Surfaces 1 to 33: radius, thickness, (index, Abbe number)."""
    return [
        (-61.575, 1.0, (1.6398, 34.6)),  # 1
        (68.594, 4.59, (1.43875, 95)),
        (-48.112, 0.1, None),
        (49.828, 3.12, (1.48749, 70.4)),
        (-254.458, d5, None),  # 5
        (28.028, 3.12, (1.497, 81.6)),
        (184.038, d7, None),
        (-88.25, 1.0, (1.83481, 42.7)),
        (6.39, 2.0, (1.84666, 23.8)),
        (20.873, 0.88, None),  # 10
        (-19.969, 0.8, (1.72916, 54.7)),
        (188.406, d12, None),
        (-111.911, 1.4, (1.72916, 54.7)),
        (-29.189, 0.1, None),
        (26.449, 2.47, (1.48749, 70.4)),  # 15
        (-15.427, 0.8, (1.84666, 23.8)),
        (-31.044, 0.24, None),
        (INF, d18, None),  # 18: stop
        (14.211, 1.41, (1.497, 81.6)),
        (96.066, 0.12, None),  # 20
        (6.943, 2.31, (1.618, 63.4)),
        (35.507, 0.9, (1.54814, 45.8)),
        (5.015, 4.27, None),
        (26.408, 1.64, (1.66446, 35.8)),
        (-19.641, 0.72, None),  # 25
        (-9.068, 0.8, (1.72342, 38)),
        (14.824, 0.15, None),
        (11.075, 2.26, (1.48749, 70.4)),
        (-20.783, 5.03, None),
        (INF, 0.55, (1.51633, 64.1)),  # 30
        (INF, 2.02, None),
        (INF, 0.5, (1.51633, 64.1)),
        (INF, d33, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8913328B2/table-16")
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
