"""US11640048B2/example-6: zoom lens, 13 elements, 100 to 349.99 mm, f/5.55 to 8.24. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d3, d7, d13, d24
    1: (100.0, 5.55, 12.21, 6.48, 40.5, 10.05, 48.38),
    2: (160.0, 6.6, 7.7, 44.75, 26.5, 7.52, 62.56),
    3: (349.99, 8.24, 3.54, 102.77, 1.91, 7.05, 84.06),
}


def rows(d3, d7, d13, d24):
    """Surfaces 1 to 24: radius, thickness, (index, Abbe number)."""
    return [
        (70.899, 2.0, (1.8919, 37.1)),  # 1
        (54.867, 8.15, (1.497, 81.5)),
        (268.615, d3, None),
        (-82.783, 1.18, (1.804, 46.5)),
        (34.353, 0.37, None),  # 5
        (35.394, 2.78, (2.00069, 25.5)),
        (89.376, d7, None),
        (65.716, 3.88, (1.48749, 70.2)),
        (-78.4, 0.15, None),
        (35.993, 5.75, (1.48749, 70.2)),  # 10
        (-48.034, 1.2, (1.90525, 35)),
        (107.202, 4.22, None),
        (INF, d13, None),  # 13: stop
        (52.41, 1.2, (1.8515, 40.8)),
        (28.281, 5.71, (1.53172, 48.8)),  # 15
        (-50.911, 15.01, None),
        (77.821, 1.6, (1.84666, 23.8)),
        (133.09, 3.06, None),
        (-67.742, 2.25, (1.71736, 29.5)),
        (-31.675, 0.97, None),  # 20
        (-35.495, 1.19, (1.7725, 49.6)),
        (-277.702, 6.23, None),
        (-24.949, 1.2, (1.7725, 49.6)),
        (-145.477, d24, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11640048B2/example-6")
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
