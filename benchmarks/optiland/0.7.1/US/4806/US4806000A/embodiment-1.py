"""US4806000A/embodiment-1: zoom lens, 15 elements, 28.8 to 83.3 mm, f/3.5 to 4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, d9, d15, s15, d20, d26
    1: (28.8, 3.5, 41.311, 2.945, 1.945, 19.92, 39.287),
    2: (83.3, 4, 0.835, 20.744, 19.744, 2.12, 57.087),
}


def rows(d9, d15, s15, d20, d26):
    """Surfaces 1 to 27: radius, thickness, (index, Abbe number)."""
    return [
        (149.991, 3.0, (1.48749, 70.2)),  # 1
        (431.194, 0.1, None),
        (75.043, 1.7, (1.717, 48.1)),
        (25.703, 7.9, None),
        (-1130.61, 1.2, (1.79668, 45.5)),  # 5
        (29.317, 3.9, (1.80458, 25.5)),
        (56.658, 0.25, None),
        (34.009, 2.4, (1.86074, 23)),
        (47.268, d9, None),
        (36.551, 1.2, (1.86074, 23)),  # 10
        (22.699, 7.4, (1.48749, 70.2)),
        (-29.749, 1.2, (1.58144, 40.8)),
        (-52.051, 0.1, None),
        (32.773, 3.6, (1.60311, 60.7)),
        (-1305.526, s15, None),  # 15
        (INF, d15 - s15, None),  # 16: stop
        (-100.418, 1.9, (1.7847, 26.1)),
        (-32.631, 1.0, (1.5168, 64.1)),
        (410.041, 1.3, None),
        (-51.601, 1.2, (1.51835, 60.3)),  # 20
        (36.052, d20, None),
        (849.83, 5.4, (1.58913, 61.2)),
        (-29.228, 0.1, None),
        (94.23, 3.7, (1.6228, 57)),
        (-70.653, 2.7, None),  # 25
        (-29.86, 1.2, (1.79504, 28.6)),
        (-156.189, d26, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US4806000A/embodiment-1")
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
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    lens = build(rows(*spaces), focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
print(json.dumps(out))
