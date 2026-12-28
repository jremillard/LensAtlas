"""US10877241B2/data-5: zoom lens, 19 elements, 72.1 to 195 mm, f/2.89. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d6, d11, d14, d17, d26, d29, d34
    1: (72.1, 2.89, 16.7, 6.17, 7.46, 6.45, 7.57, 11.52, 15.07, 9.5),
    2: (118.62, 2.89, 10.34, 39.95, 5.69, 9.59, 4.43, 7.3, 15.39, 15.17),
    3: (195.0, 2.89, 6.33, 62.44, 2.18, 12.63, 1.39, 1.0, 19.86, 20.51),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    25: (0.0, -4.96331e-06, -6.79898e-09, 6.89175e-13, -1.69107e-14),
    26: (0.0, 6.32053e-06, -5.35102e-09, 9.97561e-12, -5.18592e-15),
    33: (-0.695822, 2.6484e-06, -3.73518e-09, 2.1953e-11, -9.36425e-14),
    34: (0.0, -7.49418e-06, 2.68983e-09, -6.11648e-12, -2.13251e-14),
}  # fmt: skip


def rows(d6, d11, d14, d17, d26, d29, d34):
    """Surfaces 1 to 34: radius, thickness, (index, Abbe number)."""
    return [
        (102.81, 8.12, (1.497, 81.5)),  # 1
        (962.108, 0.2, None),
        (99.499, 2.7, (1.6134, 44.3)),
        (51.536, 0.1, None),
        (51.757, 12.23, (1.43875, 94.7)),  # 5
        (877.113, d6, None),
        (-405.163, 1.4, (1.59522, 67.7)),
        (52.382, 4.68, None),
        (-69.233, 1.4, (1.56732, 42.8)),
        (57.11, 3.79, (1.85478, 24.8)),  # 10
        (612.471, d11, None),
        (INF, 1.0, None),  # 12: stop
        (68.751, 6.95, (1.43875, 94.7)),
        (-54.332, d14, None),
        (-39.079, 1.5, (1.816, 46.6)),  # 15
        (59.546, 4.12, (2.00069, 25.5)),
        (-202.953, d17, None),
        (119.989, 1.4, (1.84666, 23.8)),
        (62.71, 0.15, None),
        (36.102, 9.03, (1.48749, 70.2)),  # 20
        (-41.91, 1.4, (1.6668, 33)),
        (64.8, 0.15, None),
        (36.722, 9.32, (1.48749, 70.2)),
        (-66.62, 0.15, None),
        (38.106, 6.8, (1.58313, 59.4)),  # 25
        (-110.952, d26, None),
        (101.192, 2.37, (1.80518, 25.4)),
        (474.008, 1.2, (1.804, 46.5)),
        (24.082, d29, None),
        (-307.903, 1.6, (1.76385, 48.5)),  # 30
        (36.156, 10.16, (1.72047, 34.7)),
        (-50.316, 4.56, None),
        (-20.989, 2.0, (1.58913, 61.1)),
        (-56.517, d34, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10877241B2/data-5")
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
