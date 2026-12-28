"""US8614854B2/example-3: zoom lens, 19 elements, 100 to 290 mm, f/4.66 to 5.58. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d5, d10, d16, d26, d34
    1: (100.0, 4.66, 12.21, 2.78, 10.63, 8.96, 11.7, 44.878298),
    2: (150.01, 4.78, 8.21, 32.01, 8.9, 15.29, 8.45, 43.487056),
    3: (290.0, 5.58, 4.27, 56.78, 1.28, 4.45, 1.3, 69.023187),
}


def rows(d5, d10, d16, d26, d34):
    """Surfaces 1 to 34: radius, thickness, (index, Abbe number)."""
    return [
        (78.189, 6.76, (1.48749, 70.2)),  # 1
        (596.636, 6.03, None),
        (89.022, 2.4, (1.65412, 39.7)),
        (43.034, 9.16, (1.497, 81.5)),
        (282.939, d5, None),  # 5
        (-174.38, 1.3, (1.83481, 42.7)),
        (45.78, 3.23, None),
        (-54.505, 1.2, (1.63854, 55.4)),
        (55.262, 3.02, (1.84666, 23.8)),
        (-168.683, d10, None),  # 10
        (92.709, 4.65, (1.497, 81.5)),
        (-46.816, 0.15, None),
        (84.858, 4.38, (1.60311, 60.6)),
        (-50.603, 1.3, (1.85026, 32.3)),
        (3552.998, 1.0, None),  # 15
        (INF, d16, None),  # 16: stop
        (-34.063, 1.2, (1.70154, 41.2)),
        (218.901, 2.85, (1.80518, 25.4)),
        (-67.95, 21.17, None),
        (-226.863, 2.81, (1.6968, 55.5)),  # 20
        (-47.651, 5.94, None),
        (105.921, 4.29, (1.60311, 60.6)),
        (-37.342, 1.2, (1.84666, 23.8)),
        (-163.376, 0.15, None),
        (51.533, 2.47, (1.7725, 49.6)),  # 25
        (216.14, d26, None),
        (134.864, 1.2, (1.883, 40.8)),
        (28.564, 8.79, None),
        (-200.612, 3.76, (1.80518, 25.4)),
        (-27.68, 1.14, None),  # 30
        (-25.909, 1.2, (1.883, 40.8)),
        (75.617, 0.15, None),
        (46.758, 3.37, (1.69895, 30.1)),
        (-543.867, d34, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8614854B2/example-3")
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
