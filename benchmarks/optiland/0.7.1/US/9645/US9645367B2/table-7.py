"""US9645367B2/table-7: zoom lens, 18 elements, 153.7 to 439.5 mm, f/4.6 to 5.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d5, d8, d16, d25, d32
    1: (153.7, 4.6, 7.9, 19.474, 50.941, 26.674, 29.526, 50.726087),
    2: (260.0, 5.1, 4.7, 81.85, 27.957, 21.769, 19.075, 66.08558),
    3: (439.5, 5.8, 2.8, 132.02, 3.504, 9.197, 2.398, 95.33557),
}


def rows(d5, d8, d16, d25, d32):
    """Surfaces 1 to 32: radius, thickness, (index, Abbe number)."""
    return [
        (291.258, 2.95, (1.8061, 40.9)),  # 1
        (123.095, 9.351, (1.497, 81.6)),
        (4408.662, 0.1, None),
        (157.341, 8.841, (1.497, 81.6)),
        (-947.739, d5, None),  # 5
        (118.821, 4.451, (1.71736, 29.5)),
        (-507.283, 2.043, (1.7432, 49.3)),
        (59.367, d8, None),
        (73.165, 4.011, (1.51633, 64.1)),
        (2511.173, 2.025, None),  # 10
        (-80.697, 1.45, (1.8061, 40.9)),
        (426.128, 1.342, None),
        (52.061, 6.645, (1.62004, 36.3)),
        (-106.304, 1.451, (1.72, 50.2)),
        (85.002, 4.701, None),  # 15
        (INF, d16, None),  # 16: stop
        (269.997, 1.654, (1.6727, 32.1)),
        (74.694, 0.783, None),
        (110.334, 6.81, (1.48749, 70.2)),
        (-70.31, 0.375, None),  # 20
        (INF, 6.836, (1.58913, 61.2)),
        (-38.39, 1.7, (1.7495, 35.3)),
        (-177.815, 0.1, None),
        (78.842, 5.42, (1.65844, 50.9)),
        (-237.757, d25, None),  # 25
        (152.521, 1.7, (1.83481, 42.7)),
        (55.04, 2.697, None),
        (1021.539, 4.919, (1.71736, 29.5)),
        (-50.116, 2.454, (1.497, 81.6)),
        (-175.242, 17.981, None),  # 30
        (-56.236, 1.34, (1.804, 46.6)),
        (385.602, d32, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9645367B2/table-7")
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
