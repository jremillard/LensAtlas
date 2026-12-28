"""US8456746B2/example-1: zoom lens, 19 elements, 8.5 to 144.5 mm, f/2 to 2.43. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 19

POSITIONS = {  # focal length, F-number, half field, d8, d15, d18
    1: (8.5, 2.0, 32.91, 0.75, 57.4, 5.35),
    2: (144.5, 2.43, 2.18, 55.12, 5.68, 2.7),
}


def rows(d8, d15, d18):
    """Surfaces 1 to 37: radius, thickness, (index, Abbe number)."""
    return [
        (-1215.866, 2.2, (1.84666, 23.8)),  # 1
        (108.711, 6.0, None),
        (142.326, 11.66, (1.48749, 70.2)),
        (-195.338, 7.29, None),
        (120.29, 9.64, (1.58913, 61.1)),  # 5
        (-239.49, 0.15, None),
        (59.619, 6.41, (1.72916, 54.7)),
        (131.851, d8, None),
        (181.14, 0.75, (1.883, 40.8)),
        (15.297, 4.97, None),  # 10
        (-126.442, 5.34, (1.80809, 22.8)),
        (-15.029, 0.7, (1.883, 40.8)),
        (71.177, 0.14, None),
        (25.438, 3.12, (1.69895, 30.1)),
        (56.384, d15, None),  # 15
        (-30.12, 1.7, (1.8061, 40.9)),
        (35.77, 3.25, (1.84666, 23.8)),
        (-12743.994, d18, None),
        (INF, 3.03, None),  # 19: stop
        (-403.202, 4.87, (1.62041, 60.3)),  # 20
        (-37.945, 0.19, None),
        (53.552, 7.91, (1.48749, 70.2)),
        (-28.176, 2.5, (1.883, 40.8)),
        (-54.394, 36.5, None),
        (-80.496, 5.32, (1.62588, 35.7)),  # 25
        (-33.779, 3.0, None),
        (716.64, 7.38, (1.51742, 52.4)),
        (-24.244, 1.2, (1.883, 40.8)),
        (-92.033, 1.1, None),
        (41.242, 6.97, (1.497, 81.5)),  # 30
        (-30.402, 1.2, (1.883, 40.8)),
        (72.269, 0.48, None),
        (43.485, 6.2, (1.497, 81.5)),
        (-38.534, 4.0, None),
        (INF, 33.0, (1.60859, 46.4)),  # 35
        (INF, 13.2, (1.5168, 64.2)),
        (INF, 6.78, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8456746B2/example-1")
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
