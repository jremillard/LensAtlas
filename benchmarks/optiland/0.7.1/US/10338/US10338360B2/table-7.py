"""US10338360B2/table-7: zoom lens, 14 elements, 56.5 to 291.179 mm, f/4.6 to 6.52. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d5, d10, d22, d26
    1: (56.5, 4.6, 14.5, 2.392, 42.965, 4.397, 52.004558),
    2: (131.898, 5.08, 6.0, 47.975, 22.371, 5.489, 57.717498),
    3: (291.179, 6.52, 2.8, 67.624, 3.0, 3.3, 81.935203),
}


def rows(d5, d10, d22, d26):
    """Surfaces 1 to 26: radius, thickness, (index, Abbe number)."""
    return [
        (63.874, 5.94, (1.51633, 64.14)),  # 1
        (875.746, 0.15, None),
        (101.587, 1.7, (1.79952, 42.22)),
        (39.902, 8.27, (1.48749, 70.24)),
        (482.084, d5, None),  # 5
        (-439.858, 1.2, (1.79952, 42.22)),
        (20.096, 2.96, (1.84666, 23.78)),
        (68.596, 2.101, None),
        (-50.048, 1.1, (1.804, 46.58)),
        (970.828, d10, None),  # 10
        (62.983, 3.22, (1.72916, 54.68)),
        (-477.061, 0.2, None),
        (29.663, 4.92, (1.497, 81.55)),
        (-56.142, 1.2, (1.8061, 33.27)),
        (135.791, 2.7, None),  # 15
        (INF, 10.22, None),  # 16: stop
        (59.144, 1.1, (1.8061, 33.27)),
        (25.469, 1.242, None),
        (112.437, 4.54, (1.58913, 61.13)),
        (-61.662, 0.2, None),  # 20
        (24.18, 3.73, (1.58313, 59.37)),
        (338.379, d22, None),
        (-376.821, 2.11, (1.78472, 25.68)),
        (-38.842, 1.993, None),
        (-34.136, 1.0, (1.7725, 49.6)),  # 25
        (32.904, d26, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10338360B2/table-7")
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
