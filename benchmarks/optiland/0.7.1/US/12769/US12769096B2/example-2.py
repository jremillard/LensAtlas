"""US12769096B2/example-2: zoom lens, 18 elements, 73.38 to 195.57 mm, f/4.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d5, d11, d18, d21, d28, d31
    1: (73.38, 4.1, 16.43, 1.72, 24.59, 19.58, 7.66, 17.72, 48.73),
    2: (132.97, 4.1, 9.24, 15.89, 10.42, 5.17, 22.08, 11.51, 54.94),
    3: (195.57, 4.1, 6.31, 24.35, 1.96, 9.07, 18.18, 2.41, 64.04),
}


def rows(d5, d11, d18, d21, d28, d31):
    """Surfaces 1 to 31: radius, thickness, (index, Abbe number)."""
    return [
        (78.498, 6.05, (1.497, 81.5)),  # 1
        (799.078, 0.15, None),
        (43.139, 1.7, (1.7888, 28.4)),
        (32.551, 10.21, (1.497, 81.5)),
        (279.702, d5, None),  # 5
        (638.262, 1.2, (1.72916, 54.7)),
        (25.021, 8.01, None),
        (-51.601, 1.2, (1.755, 52.3)),
        (88.013, 3.84, None),
        (69.755, 3.2, (1.74451, 24.6)),  # 10
        (-216.952, d11, None),
        (196.035, 5.74, (1.6727, 32.1)),
        (-31.978, 1.2, (1.95375, 32.3)),
        (-88.23, 3.31, None),
        (INF, 1.0, None),  # 15: stop
        (54.506, 1.0, (1.95375, 32.3)),
        (35.614, 6.12, (1.48749, 70.2)),
        (-115.108, d18, None),
        (-163.757, 1.0, (1.51742, 52.4)),
        (59.151, 5.3, (1.497, 81.5)),  # 20
        (-63.252, d21, None),
        (-63.413, 2.44, (1.92286, 20.9)),
        (-42.745, 0.15, None),
        (54.734, 5.19, (1.497, 81.5)),
        (-38.349, 1.4, (2.001, 29.1)),  # 25
        (34.88, 0.15, None),
        (34.7, 5.92, (1.95375, 32.3)),
        (-122.841, d28, None),
        (-100.615, 2.19, (1.89286, 20.4)),
        (-61.002, 1.0, (1.48749, 70.2)),  # 30
        (33.815, d31, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12769096B2/example-2")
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
