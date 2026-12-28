"""US9151935B2/example-3: zoom lens, 20 elements, 72 to 193.99 mm, f/4.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 20

POSITIONS = {  # focal length, F-number, half field, d7, d14, d17
    1: (72.0, 4.12, 16.72, 2.37, 30.45, 14.23),
    2: (133.08, 4.12, 9.23, 21.02, 15.63, 10.39),
    3: (193.99, 4.12, 6.36, 27.92, 0.88, 18.25),
}


def rows(d7, d14, d17):
    """Surfaces 1 to 35: radius, thickness, (index, Abbe number)."""
    return [
        (102.374, 2.1, (1.69895, 30.1)),  # 1
        (54.694, 7.66, (1.497, 81.5)),
        (1142.851, 0.15, None),
        (78.378, 5.21, (1.497, 81.5)),
        (956.143, 0.15, None),  # 5
        (102.518, 3.78, (1.497, 81.5)),
        (1046.674, d7, None),
        (-518.786, 1.2, (1.804, 46.6)),
        (33.781, 5.05, None),
        (-48.355, 1.25, (1.497, 81.5)),  # 10
        (41.605, 3.77, (1.84666, 23.9)),
        (-309.312, 0.99, None),
        (-74.468, 1.25, (1.8044, 39.6)),
        (3967.758, d14, None),
        (66.778, 1.4, (1.7495, 35.3)),  # 15
        (28.844, 6.62, (1.59522, 67.7)),
        (-95.386, d17, None),
        (-37.947, 1.5, (1.72047, 34.7)),
        (-53.052, 1.0, None),
        (INF, 0.34, None),  # 20: stop
        (43.615, 4.78, (1.83481, 42.7)),
        (-513.808, 9.75, None),
        (95.951, 2.16, (1.7495, 35.3)),
        (19.018, 6.21, (1.497, 81.5)),
        (-409.87, 2.0, None),  # 25
        (184.404, 3.09, (1.84666, 23.9)),
        (-69.455, 1.2, (1.6968, 55.5)),
        (84.028, 0.97, None),
        (-1400.736, 1.3, (1.713, 53.9)),
        (48.742, 6.31, None),  # 30
        (219.461, 7.39, (1.48749, 70.2)),
        (-22.696, 2.04, (1.7495, 35.3)),
        (-66.638, 1.01, None),
        (82.668, 2.96, (1.834, 37.2)),
        (537.134, 72.36, None),  # 35
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9151935B2/example-3")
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
