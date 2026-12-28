"""US11175485B2/example-9: zoom lens, 16 elements, 72.1 to 292 mm, f/4.68 to 5.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 18

POSITIONS = {  # focal length, F-number, half field, d5, d12, d21, d25, d29
    1: (72.1, 4.68, 16.74, 2.0, 45.487, 2.0, 21.171, 38.317866),
    2: (99.9, 4.85, 11.93, 26.074, 35.318, 3.315, 19.856, 41.051875),
    3: (292.0, 5.88, 4.13, 74.834, 2.0, 2.845, 20.326, 60.315798),
}


def rows(d5, d12, d21, d25, d29):
    """Surfaces 1 to 29: radius, thickness, (index, Abbe number)."""
    return [
        (494.4763, 3.486, (1.48749, 70.31)),  # 1
        (-654.72, 0.2, None),
        (104.3848, 1.7, (1.62004, 36.4)),
        (60.0944, 8.673, (1.497, 81.73)),
        (-2277.9468, d5, None),  # 5
        (131.3496, 1.3, (1.804, 46.6)),
        (35.6812, 7.9, None),
        (36.7192, 2.871, (1.68893, 31.16)),
        (62.4101, 4.726, None),
        (-66.4912, 1.0, (1.7, 48.11)),  # 10
        (36.3174, 3.414, (1.80518, 25.45)),
        (127.2974, d12, None),
        (90.0733, 3.862, (1.804, 46.6)),
        (-78.6804, 0.2, None),
        (33.8033, 5.583, (1.497, 81.73)),  # 15
        (-57.6791, 1.2, (1.85026, 32.35)),
        (101.7237, 1.726, None),
        (INF, 19.598, None),  # 18: stop
        (49.9975, 1.2, (1.85026, 32.35)),
        (20.1023, 4.713, (1.54814, 45.79)),  # 20
        (-72.4003, d21, None),
        (-158.447, 2.458, (1.71736, 29.57)),
        (-37.7406, 1.732, None),
        (-39.9149, 1.0, (1.7725, 49.62)),
        (43.7406, d25, None),  # 25
        (-22.3495, 1.3, (1.6968, 55.52)),
        (-32.8093, 0.2, None),
        (139.7659, 3.301, (1.8061, 40.97)),
        (-141.5832, d29, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11175485B2/example-9")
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
