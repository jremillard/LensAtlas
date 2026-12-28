"""US10585268B2/data-4: zoom lens, 15 elements, 71.92 to 292.27 mm, f/4 to 5.83. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d3, d8, d14, d20, d23, d27
    1: (71.92, 4.0, 16.74, 8.25, 35.11, 15.61, 9.55, 40.15, 8.32),
    2: (131.6, 4.79, 9.34, 45.22, 24.12, 12.05, 7.89, 8.16, 56.52),
    3: (292.27, 5.83, 4.23, 78.57, 1.74, 18.77, 2.12, 16.21, 69.89),
}


def rows(d3, d8, d14, d20, d23, d27):
    """Surfaces 1 to 27: radius, thickness, (index, Abbe number)."""
    return [
        (70.673, 2.1, (1.9165, 31.6)),  # 1
        (54.604, 8.0, (1.497, 81.5)),
        (-950.683, d3, None),
        (-120.693, 1.6, (1.816, 46.6)),
        (134.231, 2.02, None),  # 5
        (-72.556, 1.6, (1.883, 40.8)),
        (44.763, 4.2, (1.84666, 23.8)),
        (-184.596, d8, None),
        (INF, 0.98, None),  # 9: stop
        (120.5, 3.0, (1.883, 40.8)),  # 10
        (-112.138, 0.15, None),
        (45.495, 5.5, (1.497, 81.5)),
        (-72.512, 1.25, (2.001, 29.1)),
        (404.349, d14, None),
        (57.791, 1.3, (2.001, 29.1)),  # 15
        (30.842, 3.0, None),
        (162.567, 2.7, (1.7725, 49.6)),
        (-287.655, 0.15, None),
        (32.412, 5.5, (1.48749, 70.2)),
        (-67.048, d20, None),  # 20
        (-107.987, 3.0, (1.72047, 34.7)),
        (-34.786, 1.15, (1.53775, 74.7)),
        (29.728, d23, None),
        (400.072, 3.0, (1.7725, 49.6)),
        (-700.306, 1.5, None),  # 25
        (-159.978, 2.0, (1.43875, 94.9)),
        (160.041, d27, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10585268B2/data-4")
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
