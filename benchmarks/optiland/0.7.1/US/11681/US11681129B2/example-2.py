"""US11681129B2/example-2: zoom lens, 8 elements, 3.4 to 8.5 mm, f/2.27 to 3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d6, d15
    1: (3.4, 2.27, 43.62, 11.23, 5.76),
    2: (5.95, 2.86, 28.58, 4.06, 8.98),
    3: (8.5, 3.5, 20.87, 1.2, 12.2),
}


def rows(d6, d15):
    """Surfaces 1 to 17: radius, thickness, (index, Abbe number)."""
    return [
        (49.926, 0.6, (1.90366, 31.3)),  # 1
        (5.286, 2.65, None),
        (-16.5, 0.4, (1.72916, 54.7)),
        (16.398, 0.37, None),
        (12.284, 1.67, (1.92286, 18.9)),  # 5
        (-126.006, d6, None),
        (INF, 0.1, None),  # 7: stop
        (11.018, 0.3, (1.84666, 23.8)),
        (5.5, 2.17, (1.497, 81.5)),
        (-19.883, 0.1, None),  # 10
        (5.65, 3.93, (1.84666, 23.8)),
        (4.302, 0.88, None),
        (7.8, 3.13, (1.59522, 67.7)),
        (-3.63, 0.5, (1.90366, 31.3)),
        (-7.222, d15, None),  # 15
        (INF, 0.8, (1.52, 61.4)),
        (INF, 0.37, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11681129B2/example-2")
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
