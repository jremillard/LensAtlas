"""US12613398B2/example-3: zoom lens, 28 elements, 28 to 504 mm, f/2.8 to 5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 30

POSITIONS = {  # focal length, F-number, half field, d17, d26, d29
    1: (28.0, 2.8, 11.11, 0.74, 57.43, 15.85),
    2: (119.0, 2.8, 2.65, 44.08, 9.56, 20.37),
    3: (504.0, 5.0, 0.63, 62.1, 10.07, 1.85),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    32: (0.0, 1.77322e-06, -3.26624e-10, -3.11948e-12, 2.57352e-15),
}  # fmt: skip


def rows(d17, d26, d29):
    """Surfaces 1 to 51: radius, thickness, (index, Abbe number)."""
    return [
        (312.415, 8.7, (1.48749, 70.2)),  # 1
        (-526.366, 0.2, None),
        (118.507, 18.93, (1.43875, 94.7)),
        (-201.493, 2.5, (1.6516, 58.5)),
        (-602.827, 0.3, None),  # 5
        (73.388, 15.98, (1.43875, 94.7)),
        (-10876.935, 2.5, (1.48749, 70.2)),
        (53.25, 18.29, None),
        (-212.675, 2.5, (1.755, 52.3)),
        (175.75, 9.73, None),  # 10
        (109.348, 9.83, (1.43387, 95.1)),
        (-195.197, 0.2, None),
        (66.803, 8.71, (1.43387, 95.1)),
        (584.388, 2.08, None),
        (299.691, 3.03, (1.75106, 43.1)),  # 15
        (INF, 2.0, (1.83481, 42.7)),
        (209.231, d17, None),
        (69.557, 0.9, (1.75106, 43.1)),
        (17.145, 4.6, None),
        (-52.263, 4.75, (1.673, 38.3)),  # 20
        (-13.631, 0.8, (1.618, 63.3)),
        (42.549, 0.46, None),
        (25.692, 3.72, (1.6134, 44.3)),
        (-57.095, 0.96, None),
        (-26.891, 0.8, (1.53775, 74.7)),  # 25
        (170.641, d26, None),
        (-36.081, 0.8, (1.717, 47.9)),
        (37.154, 2.47, (1.84666, 23.8)),
        (211.066, d29, None),
        (INF, 0.5, None),  # 30: stop
        (50.022, 6.35, (1.59522, 67.7)),
        (-62.652, 0.1, None),
        (135.459, 4.56, (1.43875, 94.7)),
        (-51.765, 0.1, None),
        (192.093, 5.74, (1.43875, 94.7)),  # 35
        (-28.092, 0.9, (1.8061, 40.9)),
        (442.761, 34.53, None),
        (18.4, 7.39, (1.43875, 94.7)),
        (-126.75, 3.4, None),
        (-200.583, 0.8, (1.6516, 58.5)),  # 40
        (11.739, 6.83, (1.60342, 38)),
        (-39.211, 1.39, None),
        (-24.344, 0.8, (1.95375, 32.3)),
        (17.897, 3.98, (1.56732, 42.8)),
        (-57.962, 0.1, None),  # 45
        (49.408, 1.03, (1.54072, 47.2)),
        (52.098, 2.19, (1.8592, 33)),
        (-404.43, 5.0, None),
        (INF, 33.0, (1.60859, 46.4)),
        (INF, 13.2, (1.5168, 64.2)),  # 50
        (INF, 7.39, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12613398B2/example-3")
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
