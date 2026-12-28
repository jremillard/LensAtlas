"""US8908298B2/embodiment-2: zoom lens, 14 elements, 15.3 to 44.1 mm, f/2.8 to 3.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d5, d12, d16, d25, d29
    1: (15.3, 2.8, 19.0, 3.4, 3.919, 6.112, 12.97, 0.529541),
    2: (26.0, 3.2, 10.9, 19.692, 2.729, 2.484, 14.754, 0.529245),
    3: (44.1, 3.4, 6.3, 33.068, 1.25, 0.6, 15.215, 0.529391),
}


def rows(d5, d12, d16, d25, d29):
    """Surfaces 1 to 29: radius, thickness, (index, Abbe number)."""
    return [
        (222.552, 1.0, (1.834, 37.3)),  # 1
        (51.255, 4.465, (1.497, 81.6)),
        (-78.678, 1.682, None),
        (35.854, 3.48, (1.497, 81.6)),
        (137.718, d5, None),  # 5
        (-73.922, 0.9, (1.72916, 54.7)),
        (32.989, 0.601, None),
        (-91.589, 1.0, (1.65132, 57.7)),
        (8.63, 2.431, (1.84533, 29.4)),
        (50.943, 3.644, None),  # 10
        (-18.067, 0.9, (1.70025, 55.4)),
        (39.329, d12, None),
        (INF, 1.4, None),  # 13: stop
        (37.781, 2.457, (1.48759, 70.3)),
        (-8.412, 0.9, (1.80463, 45.2)),  # 15
        (-16.728, d16, None),
        (13.683, 2.714, (1.772, 49.7)),
        (-303.835, 0.12, None),
        (10.757, 3.008, (1.497, 81.6)),
        (-43.872, 1.4, (1.805, 34.7)),  # 20
        (8.197, 1.017, None),
        (27.395, 2.195, (1.83391, 42.1)),
        (-20.136, 1.434, None),
        (-9.233, 4.371, (1.847, 23.8)),
        (-14.029, d25, None),  # 25
        (INF, 0.55, (1.51633, 64.1)),
        (INF, 2.02, None),
        (INF, 0.5, (1.51633, 64.1)),
        (INF, d29, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8908298B2/embodiment-2")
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
