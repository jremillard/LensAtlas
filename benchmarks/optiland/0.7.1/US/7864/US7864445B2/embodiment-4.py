"""US7864445B2/embodiment-4: zoom lens, 23 elements, 72.13 to 193.98 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 23

POSITIONS = {  # focal length, F-number, half field, d10, d17, d22, d42
    1: (72.13, 2.9, 17.0, 1.98, 24.9, 14.04, 55.077008),
    2: (135.0, 2.9, None, 27.47, 12.73, 0.73, 55.065777),
    3: (193.98, 2.9, None, 36.56, 1.08, 3.28, 55.083175),
}


def rows(d10, d17, d22, d42):
    """Surfaces 1 to 42: radius, thickness, (index, Abbe number)."""
    return [
        (178.396, 2.8, (1.7495, 35.3)),  # 1
        (96.817, 1.92, None),
        (141.267, 6.63, (1.497, 81.5)),
        (-796.577, 0.1, None),
        (70.062, 6.78, (1.497, 81.5)),  # 5
        (160.912, 15.0, None),
        (60.738, 2.2, (1.7552, 27.5)),
        (52.804, 2.43, None),
        (71.24, 8.45, (1.43387, 95.1)),
        (-708.169, d10, None),  # 10
        (-297.561, 1.4, (1.804, 46.6)),
        (37.661, 5.57, None),
        (-71.442, 1.4, (1.497, 81.5)),
        (41.86, 5.23, (1.84666, 23.9)),
        (852.898, 2.51, None),  # 15
        (-62.738, 1.4, (1.6968, 55.5)),
        (-418.998, d17, None),
        (173.45, 4.69, (1.6779, 55.3)),
        (-72.652, 0.15, None),
        (883.115, 5.85, (1.497, 81.5)),  # 20
        (-42.273, 1.45, (1.834, 37.2)),
        (-132.104, d22, None),
        (INF, 0.39, None),  # 23: stop
        (62.489, 3.69, (1.804, 46.6)),
        (346.067, 0.2, None),  # 25
        (56.94, 5.26, (1.7725, 49.6)),
        (121.261, 1.67, None),
        (-292.931, 1.6, (1.74, 28.3)),
        (41.019, 8.0, (1.497, 81.5)),
        (-94.863, 3.2, None),  # 30
        (2600.152, 4.01, (1.80518, 25.4)),
        (-56.623, 1.4, (1.58313, 59.4)),
        (37.268, 4.66, None),
        (-70.799, 1.4, (1.744, 44.8)),
        (1687.221, 3.6, None),  # 35
        (199.804, 3.81, (1.804, 46.6)),
        (-85.157, 4.81, None),
        (218.272, 9.53, (1.48749, 70.2)),
        (-30.19, 2.0, (1.834, 37.2)),
        (-117.78, 5.0, None),  # 40
        (99.886, 2.8, (1.834, 37.2)),
        (265.603, d42, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7864445B2/embodiment-4")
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
