"""US10725272B2/example-4: zoom lens, 14 elements, 71.4 to 292 mm, f/4.7 to 6.48. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d5, d10, d12, d24
    1: (71.4, 4.7, 11.39, 3.0, 32.425, 11.493, 39.117242),
    2: (100.0, 4.69, 8.02, 26.086, 27.561, 14.07, 38.517936),
    3: (292.0, 6.48, 2.74, 53.441, 2.0, 16.477, 66.115176),
}


def rows(d5, d10, d12, d24):
    """Surfaces 1 to 24: radius, thickness, (index, Abbe number)."""
    return [
        (86.4475, 5.443, (1.5168, 63.88)),  # 1
        (-981.169, 0.2, None),
        (146.3378, 1.5, (1.62004, 36.4)),
        (41.2453, 8.0, (1.5168, 63.88)),
        (1154.1773, d5, None),  # 5
        (-105.1301, 1.0, (1.6968, 55.52)),
        (20.4832, 4.124, (1.80518, 25.45)),
        (77.3629, 1.964, None),
        (-62.6354, 1.0, (1.834, 37.18)),
        (142.2611, d10, None),  # 10
        (123.7504, 3.431, (1.58913, 61.22)),
        (-57.1062, d12, None),
        (33.813, 5.634, (1.497, 81.73)),
        (-38.7693, 1.0, (1.80518, 25.45)),
        (-194.5892, 1.688, None),  # 15
        (INF, 21.0, None),  # 16: stop
        (-99.8095, 3.775, (1.66755, 41.87)),
        (-18.8632, 1.0, (1.58913, 61.22)),
        (36.8056, 2.5, None),
        (34.3226, 3.724, (1.5168, 63.88)),  # 20
        (-51.2601, 11.445, None),
        (-20.6818, 1.0, (1.7725, 49.62)),
        (51.2093, 3.854, (1.60342, 38.03)),
        (-30.0976, d24, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10725272B2/example-4")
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
