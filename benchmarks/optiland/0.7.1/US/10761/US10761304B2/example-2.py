"""US10761304B2/example-2: zoom lens, 17 elements, 72.1 to 292 mm, f/4.54 to 5.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 20

POSITIONS = {  # focal length, F-number, half field, d5, d14, d20, d23, d31
    1: (72.1, 4.54, 16.79, 2.0, 43.552, 21.465, 2.0, 38.314222),
    2: (100.0, 4.76, 11.99, 25.989, 33.897, 19.956, 3.509, 41.609346),
    3: (292.0, 5.88, 4.14, 75.552, 2.0, 21.465, 2.0, 61.313632),
}


def rows(d5, d14, d20, d23, d31):
    """Surfaces 1 to 31: radius, thickness, (index, Abbe number)."""
    return [
        (524.308, 3.649, (1.48749, 70.31)),  # 1
        (-473.1509, 0.2, None),
        (99.8647, 1.7, (1.6727, 32.19)),
        (65.5021, 8.68, (1.497, 81.73)),
        (1712.5853, d5, None),  # 5
        (93.517, 1.0, (1.834, 37.18)),
        (34.3474, 6.92, None),
        (-111.6255, 1.0, (1.603, 65.44)),
        (-404.2382, 0.2, None),
        (45.6203, 2.882, (1.84666, 23.8)),  # 10
        (103.299, 3.776, None),
        (-66.2945, 1.0, (1.7, 48.11)),
        (38.432, 3.453, (1.79504, 28.69)),
        (151.5709, d14, None),
        (101.1563, 3.699, (1.804, 46.6)),  # 15
        (-81.9293, 0.2, None),
        (39.5595, 5.119, (1.497, 81.73)),
        (-67.2517, 1.0, (1.85026, 32.35)),
        (148.7139, 1.531, None),
        (INF, d20, None),  # 20: stop
        (99.636, 4.438, (1.5168, 63.88)),
        (-28.3755, 1.0, (1.8061, 40.97)),
        (-55.9883, d23, None),
        (-69.2441, 1.0, (1.90366, 31.27)),
        (64.7455, 7.965, None),  # 25
        (1599.2908, 4.469, (1.6727, 32.19)),
        (-30.6814, 16.326, None),
        (-23.5416, 1.0, (1.804, 46.6)),
        (-175.4914, 0.343, None),
        (82.8193, 3.436, (1.6727, 32.19)),  # 30
        (-167.6215, d31, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10761304B2/example-2")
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
