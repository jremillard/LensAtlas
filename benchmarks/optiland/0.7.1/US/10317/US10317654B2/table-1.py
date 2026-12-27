"""US10317654B2/table-1: zoom lens, 15 elements, 56.6 to 194 mm, f/4.11 to 5.82. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 18

POSITIONS = {  # focal length, F-number, half field, d5, d10, d12, d26
    1: (56.6, 4.11, 14.23, 2.595, 28.666, 5.674, 23.644889),
    2: (135.0, 5.27, None, 24.025, 9.576, 12.431, 39.592992),
    3: (194.0, 5.82, None, 28.556, 1.98, 12.086, 52.681879),
}


def rows(d5, d10, d12, d26):
    """Surfaces 1 to 26: radius, thickness, (index, Abbe number)."""
    return [
        (51.1394, 5.8, (1.48749, 70.31)),  # 1
        (1133.2099, 0.1, None),
        (82.002, 1.5, (1.6727, 32.19)),
        (33.978, 6.2, (1.5168, 63.88)),
        (133.9229, d5, None),  # 5
        (-577.3429, 1.0, (1.7725, 49.62)),
        (21.5312, 3.4, (1.84666, 23.8)),
        (63.3609, 3.4167, None),
        (-39.1089, 1.0, (1.62299, 58.12)),
        (126.2187, d10, None),  # 10
        (2276.1596, 3.2242, (1.603, 65.44)),
        (-37.4736, d12, None),
        (23.647, 3.8, (1.48749, 70.31)),
        (161.4472, 0.1, None),
        (35.8671, 4.4658, (1.49782, 82.57)),  # 15
        (-50.2203, 1.6, (1.902, 25.26)),
        (64.6451, 5.3469, None),
        (INF, 7.4591, None),  # 18: stop
        (-157.1854, 2.9, (1.85026, 32.35)),
        (-14.7113, 0.9, (1.795, 45.31)),  # 20
        (35.0299, 2.2, None),
        (29.4465, 1.0, (1.8061, 40.97)),
        (21.3319, 3.3, (1.60342, 38.03)),
        (-48.3688, 11.6956, None),
        (-16.7768, 1.0, (1.744, 44.81)),  # 25
        (-31.2907, d26, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10317654B2/table-1")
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
