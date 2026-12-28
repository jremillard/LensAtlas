"""US10761304B2/example-3: zoom lens, 17 elements, 72.1 to 292 mm, f/4.53 to 5.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 18

POSITIONS = {  # focal length, F-number, half field, d5, d12, d18, d21, d31
    1: (72.1, 4.53, 16.75, 2.0, 42.901, 22.086, 2.0, 38.314932),
    2: (99.9, 4.71, 11.93, 26.748, 33.607, 20.598, 3.489, 41.088093),
    3: (292.0, 5.88, 4.12, 74.901, 2.0, 21.608, 2.479, 61.309891),
}


def rows(d5, d12, d18, d21, d31):
    """Surfaces 1 to 31: radius, thickness, (index, Abbe number)."""
    return [
        (394.8396, 3.845, (1.48749, 70.31)),  # 1
        (-543.4808, 0.2, None),
        (105.1984, 1.7, (1.6727, 32.19)),
        (67.0764, 8.688, (1.497, 81.73)),
        (3999.365, d5, None),  # 5
        (187.7927, 1.0, (1.83481, 42.73)),
        (39.3002, 8.392, None),
        (40.6875, 2.537, (1.84666, 23.8)),
        (61.956, 4.302, None),
        (-65.9607, 1.0, (1.7, 48.11)),  # 10
        (47.5227, 2.966, (1.84666, 23.8)),
        (155.3071, d12, None),
        (100.122, 3.921, (1.804, 46.6)),
        (-71.7118, 0.2, None),
        (39.6874, 5.409, (1.497, 81.73)),  # 15
        (-55.1551, 1.0, (1.85026, 32.35)),
        (138.4368, 1.566, None),
        (INF, d18, None),  # 18: stop
        (90.1287, 4.43, (1.5168, 63.88)),
        (-29.8148, 1.0, (1.834, 37.18)),  # 20
        (-56.5509, d21, None),
        (-89.4853, 1.0, (1.90366, 31.27)),
        (58.7258, 1.623, None),
        (-119.8149, 1.0, (1.7725, 49.62)),
        (125.4243, 2.815, None),  # 25
        (86.3318, 5.24, (1.6727, 32.19)),
        (-30.2745, 18.277, None),
        (-22.8447, 1.0, (1.804, 46.6)),
        (-60.6486, 0.2, None),
        (89.8891, 2.703, (1.66446, 35.87)),  # 30
        (3303.4609, d31, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10761304B2/example-3")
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
