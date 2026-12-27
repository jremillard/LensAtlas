"""US7796344B2/example-6: zoom lens, 14 elements, 41.203 to 194.045 mm, f/3.79 to 6.27. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d5, d11, d17, d22, d24, d26
    1: (41.2032, 3.78895, 16.2596, 2.5, 30.8728, 14.2711, 27.3576, 6.9999, 1.029581),
    2: (89.4043, 3.83625, None, 40.8069, 15.8915, 4.6788, 19.475, 16.6358, 1.025014),
    3: (194.0453, 6.26967, None, 49.0288, 1.4999, 17.4979, 1.6, 52.9503, 0.899251),
}


def rows(d5, d11, d17, d22, d24, d26):
    """Surfaces 1 to 26: radius, thickness, (index, Abbe number)."""
    return [
        (105.7695, 1.5, (1.878, 38.2)),  # 1
        (53.7768, 6.6646, (1.497, 81.6)),
        (340.1335, 0.1936, None),
        (46.971, 7.4098, (1.497, 81.6)),
        (373.4052, d5, None),  # 5
        (-52.7281, 0.9, (1.7567, 36.3)),
        (26.4086, 2.9717, (1.82114, 24.1)),
        (-861.1941, 1.0, None),
        (-421.2972, 0.8, (1.7567, 36.3)),
        (19.8258, 2.4708, (1.84666, 23.8)),  # 10
        (50.877, d11, None),
        (INF, 1.5, None),  # 12: stop
        (203.5946, 1.6371, (1.5938, 61.4)),
        (-85.3076, 0.1992, None),
        (91.2052, 2.6441, (1.5254, 70.5)),  # 15
        (-31.8136, 0.9002, (1.83918, 23.9)),
        (-60.2942, d17, None),
        (-99.0146, 2.947, (1.5254, 70.5)),
        (-22.7051, 1.0004, (1.84666, 23.8)),
        (-54.2251, 6.0, None),  # 20
        (138.0364, 2.7103, (1.80518, 25.5)),
        (-60.8411, d22, None),
        (-97.8817, 0.7743, (1.497, 81.6)),
        (31.9535, d24, None),
        (INF, 4.2, (1.5168, 64.2)),  # 25
        (INF, d26, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7796344B2/example-6")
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
