"""US8023814B2/example-3: zoom lens, 18 elements, 13.882 to 135.292 mm, f/4 to 6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d5, d12, d14, d32, d34
    1: (13.8816, 4.00307, 21.54645, 0.6598, 2.0929, 18.912, 1.9384, 10.690648),
    2: (44.31, 5.40538, None, 22.7406, 3.2189, 8.7968, 19.7994, 10.713505),
    3: (135.2916, 5.99705, None, 41.721, 7.1676, 2.7269, 32.3388, 10.741326),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (-4.63021, 2.48887e-05, -8.40845e-08, -7.99164e-10, 8.24811e-12, -1.11332e-14),
    13: (0.0, -4.90964e-05, 1.59884e-06, -3.80642e-08, 1.89425e-11, 6.27292e-12),
    14: (-48.0635, -4.73983e-05, 1.93516e-06, -5.59716e-08, 5.06744e-10, 7.60511e-13),
    16: (0.0, -8.98901e-06, 1.86825e-07, -2.18893e-09, -6.51294e-11, -7.88436e-14),
    17: (0.0, 2.49414e-05, -5.17973e-08, 1.07578e-09, -1.09559e-10, 2.6243e-13),
    22: (0.0, 3.00044e-05, 9.15117e-08, 7.25391e-09, -7.93499e-11, 0.0),
}  # fmt: skip


def rows(d5, d12, d14, d32, d34):
    """Surfaces 1 to 34: radius, thickness, (index, Abbe number)."""
    return [
        (87.5736, 1.5004, (1.84666, 23.8)),  # 1
        (49.1665, 5.9551, (1.497, 81.6)),
        (-2809.3753, 0.15, None),
        (47.7446, 4.9876, (1.713, 53.9)),
        (153.0947, d5, None),  # 5
        (73.9972, 0.1, (1.51358, 51.6)),
        (52.3245, 1.1, (1.883, 40.8)),
        (11.8798, 6.0865, None),
        (-19.9486, 0.8035, (1.883, 40.8)),
        (-51.9534, 0.8448, None),  # 10
        (29.6233, 2.5921, (1.94595, 18)),
        (-56.591, d12, None),
        (-19.8656, 1.2066, (1.8042, 46.5)),
        (121.1078, d14, None),
        (INF, 0.8188, None),  # 15: stop
        (23.3178, 2.3602, (1.694, 56.3)),
        (-61.4197, 1.014, None),
        (14.7105, 3.2794, (1.713, 53.9)),
        (-214.8863, 0.843, (2.00069, 25.5)),
        (15.1561, 1.6184, None),  # 20
        (29.4778, 4.925, (1.59201, 67)),
        (-21.2943, 0.9414, None),
        (84.7816, 3.0008, (1.80519, 25.4)),
        (-13.9968, 0.8339, (1.83481, 42.7)),
        (16.546, 1.6599, None),  # 25
        (22.5939, 4.2083, (1.497, 81.6)),
        (-15.3261, 0.8, (1.83481, 42.7)),
        (-61.4534, 1.4938, None),
        (-15.3984, 0.8, (1.726, 53.4)),
        (-31.4097, 0.1, None),  # 30
        (36.457, 2.5042, (1.51633, 64)),
        (-64.853, d32, None),
        (INF, 4.2, (1.5168, 64.2)),
        (INF, d34, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8023814B2/example-3")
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
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
