"""US10295806B2/embodiment-13: zoom lens, 23 elements, 10 to 25 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 24

POSITIONS = {  # focal length, F-number, half field, d16, d23, d26, d30
    1: (10.0, 4.0, 57.26, 1.0, 26.97, 10.7, 1.3),
    2: (15.33, 4.0, 45.41, 13.5, 14.47, 6.04, 5.96),
    3: (25.0, 4.0, 31.88, 26.01, 1.96, 0.96, 11.04),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (-5.20252, 6.93162e-06, -3.48364e-09, 1.15224e-12),
    4: (-0.892189, 9.47333e-06, 1.43616e-08, -6.89888e-11),
    41: (0.265127, 2.18668e-06, -9.56049e-10, 4.40037e-12),
}  # fmt: skip


def rows(d16, d23, d26, d30):
    """Surfaces 1 to 41: radius, thickness, (index, Abbe number)."""
    return [
        (113.875, 2.35, (1.7725, 49.6)),  # 1
        (22.905, 16.18, None),
        (64.613, 1.9, (1.58313, 59.4)),
        (19.323, 9.47, None),
        (147.352, 1.9, (1.6968, 55.5)),  # 5
        (37.841, 5.03, None),
        (51.441, 1.9, (1.59522, 67.7)),
        (28.629, 8.53, (1.6727, 32.1)),
        (-250.401, 1.18, None),
        (80.712, 5.39, (1.62041, 60.3)),  # 10
        (-199.467, 4.62, None),
        (605.988, 1.5, (1.85478, 24.8)),
        (26.482, 5.16, (1.497, 81.5)),
        (142.077, 0.2, None),
        (51.952, 7.04, (1.76385, 48.5)),  # 15
        (-51.034, d16, None),
        (410.168, 1.0, (1.883, 40.8)),
        (19.46, 3.25, None),
        (-103.953, 1.0, (1.7725, 49.6)),
        (86.083, 1.0, None),  # 20
        (37.125, 1.0, (1.497, 81.5)),
        (31.52, 2.48, (1.85478, 24.8)),
        (445.525, d23, None),
        (INF, 1.41, None),  # 24: stop
        (86.927, 2.5, (1.6968, 55.5)),  # 25
        (-754.927, d26, None),
        (27.82, 1.15, (1.95375, 32.3)),
        (17.29, 0.16, None),
        (17.185, 5.31, (1.48749, 70.2)),
        (-35.18, d30, None),  # 30
        (-39.396, 1.15, (1.883, 40.8)),
        (31.057, 5.12, (1.84666, 23.8)),
        (-58.946, 14.36, None),
        (51.155, 4.96, (1.48749, 70.2)),
        (-47.333, 0.2, None),  # 35
        (-149.89, 1.3, (1.95375, 32.3)),
        (19.099, 6.12, (1.497, 81.5)),
        (-276.992, 6.54, None),
        (130.257, 10.23, (1.497, 81.5)),
        (-20.271, 2.0, (2.001, 29.1)),  # 40
        (-25.872, 40.83, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10295806B2/embodiment-13")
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
