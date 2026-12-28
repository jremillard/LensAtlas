"""US11681129B2/example-3: zoom lens, 9 elements, 3.48 to 8.52 mm, f/2.27 to 3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d6, d17
    1: (3.48, 2.27, 42.98, 11.18, 5.14),
    2: (6.0, 2.86, 28.38, 4.29, 8.46),
    3: (8.52, 3.5, 20.82, 1.48, 11.79),
}


def rows(d6, d17):
    """Surfaces 1 to 19: radius, thickness, (index, Abbe number)."""
    return [
        (67.304, 0.55, (1.90366, 31.3)),  # 1
        (6.111, 2.28, None),
        (-33.148, 0.45, (1.6968, 55.5)),
        (8.48, 0.78, None),
        (9.979, 1.66, (1.92286, 18.9)),  # 5
        (63.083, d6, None),
        (INF, 0.0, None),  # 7: stop
        (15.89, 1.6, (1.497, 81.5)),
        (-45.173, 0.1, None),
        (9.109, 1.2, (1.497, 81.5)),  # 10
        (51.568, 0.1, None),
        (5.915, 2.77, (1.497, 81.5)),
        (-9.222, 0.58, (1.59551, 39.2)),
        (4.334, 1.1, None),
        (8.808, 3.13, (1.65844, 50.9)),  # 15
        (-4.145, 1.08, (1.90366, 31.3)),
        (-10.176, d17, None),
        (INF, 0.8, (1.52, 61.4)),
        (INF, 0.36, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11681129B2/example-3")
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
