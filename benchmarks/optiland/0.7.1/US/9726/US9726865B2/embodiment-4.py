"""US9726865B2/embodiment-4: zoom lens, 16 elements, 36.11 to 79.07 mm, f/4.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d13, d19, d24, d29
    1: (36.11, 4.1, 31.9, 4.76, 20.427, 4.552, 5.828, 48.06101),
    2: (51.17, 4.1, 22.9, 15.301, 9.601, 6.691, 2.666, 55.945983),
    3: (79.07, 4.1, 15.0, 43.289, 2.513, 9.23, 2.0, 58.898261),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 4.024e-06, -1.018e-09, 1.014e-11, -9.418e-15),
    17: (0.0, -5.414e-06, -1.874e-08, 1.547e-10, -6.93e-13),
    25: (0.0, -7.578e-06, 1.095e-08, -7.537e-11, 2.086e-13),
}  # fmt: skip


def rows(d5, d13, d19, d24, d29):
    """Surfaces 1 to 29: radius, thickness, (index, Abbe number)."""
    return [
        (28758.804, 1.96, (1.84666, 23.8)),  # 1
        (146.807, 5.33, (1.741, 52.7)),
        (-2188.728, 0.1, None),
        (66.241, 5.21, (1.816, 46.6)),
        (132.631, d5, None),  # 5
        (125.752, 1.8, (1.72916, 54.7)),
        (19.796, 6.46, None),
        (-88.906, 1.4, (1.834, 37.2)),
        (49.851, 0.1, None),
        (33.761, 7.5, (1.8, 29.9)),  # 10
        (-53.342, 4.31, None),
        (-24.898, 1.74, (1.61272, 58.7)),
        (-75.917, d13, None),
        (INF, 3.15, None),  # 14: stop
        (51.946, 4.9, (1.603, 65.5)),  # 15
        (-77.894, 0.3, None),
        (71.127, 5.52, (1.52501, 70.4)),
        (-25.145, 1.5, (1.80518, 25.4)),
        (-38.032, d19, None),
        (-36.761, 4.99, (1.72, 50.2)),  # 20
        (-16.613, 1.5, (1.6516, 58.5)),
        (58.421, 3.69, None),
        (-37.199, 2.62, (1.59551, 39.2)),
        (-26.318, d24, None),
        (65.515, 6.84, (1.497, 81.6)),  # 25
        (-41.366, 0.2, None),
        (-558.125, 1.2, (1.59551, 39.2)),
        (28.478, 4.39, (1.497, 81.6)),
        (103.934, d29, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9726865B2/embodiment-4")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^2
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == STOP,
            **extra,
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
