"""US10310241B2/table-33: zoom lens, 15 elements, 56 to 291.999 mm, f/4.6 to 6.48. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d5, d10, d16, d22, d26, d28
    1: (56.0, 4.6, 14.8, 3.0, 36.367, 14.122, 2.544, 15.309, 37.60337),
    2: (123.12, 5.6, 6.6, 47.542, 19.174, 12.549, 3.685, 14.168, 56.372049),
    3: (291.999, 6.48, 2.8, 86.031, 2.5, 15.563, 1.913, 15.94, 70.041225),
}


def rows(d5, d10, d16, d22, d26, d28):
    """Surfaces 1 to 28: radius, thickness, (index, Abbe number)."""
    return [
        (74.014, 5.94, (1.48749, 70.24)),  # 1
        (915.456, 0.15, None),
        (121.231, 1.7, (1.7859, 44.2)),
        (47.604, 8.21, (1.48749, 70.24)),
        (748.965, d5, None),  # 5
        (-190.634, 0.9, (1.741, 52.64)),
        (23.71, 2.96, (1.84666, 23.78)),
        (47.887, 2.63, None),
        (-37.671, 0.8, (1.618, 63.33)),
        (-145.43, d10, None),  # 10
        (93.946, 3.22, (1.72916, 54.68)),
        (-101.424, 1.64, None),
        (33.772, 4.92, (1.59522, 67.73)),
        (-51.804, 1.1, (1.8061, 33.27)),
        (119.681, 2.851, None),  # 15
        (INF, d16, None),  # 16: stop
        (63.455, 1.0, (1.834, 37.34)),
        (24.801, 3.719, None),
        (30.359, 4.392, (1.497, 81.55)),
        (-87.115, 0.51, None),  # 20
        (42.618, 2.92, (1.6968, 55.53)),
        (226.723, d22, None),
        (-126.233, 2.109, (1.76182, 26.52)),
        (-40.199, 2.0, None),
        (-36.365, 0.7, (1.6968, 55.53)),  # 25
        (37.591, d26, None),
        (51.84, 2.055, (1.51742, 52.43)),
        (87.69, d28, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10310241B2/table-33")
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
