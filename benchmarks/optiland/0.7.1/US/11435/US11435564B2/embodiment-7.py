"""US11435564B2/embodiment-7: zoom lens, 24 elements, 24.8 to 70 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 26

POSITIONS = {  # focal length, F-number, half field, d15, d17, d22, d25, d28
    1: (24.8, 2.9, 41.1, 0.88, 0.89, 38.38, 2.73, 25.78),
    2: (45.0, 2.9, 25.68, 7.17, 32.53, 12.6, 4.29, 12.08),
    3: (70.0, 2.9, 17.17, 10.93, 51.49, 3.44, 1.3, 1.5),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 8.24631e-07, 1.27031e-11, -5.44726e-14, 2.10763e-17, -3.26112e-21),
    8: (0.0, 5.63194e-07, -2.33714e-11, -4.2322e-14, 1.43638e-18, -5.10601e-21),
    18: (0.0, 1.309e-06, -3.23859e-09, 1.49679e-11, -4.01903e-14, 3.92673e-17),
    27: (0.0, -3.31989e-06, 8.84718e-10, -5.65991e-14, 0.0, 0.0),
}  # fmt: skip


def rows(d15, d17, d22, d25, d28):
    """Surfaces 1 to 43: radius, thickness, (index, Abbe number)."""
    return [
        (256.003, 3.77, (1.801, 35)),  # 1
        (38.263, 21.87, None),
        (-97.467, 2.4, (1.64, 60.1)),
        (183.261, 2.91, None),
        (107.016, 6.41, (1.89286, 20.4)),  # 5
        (1256.832, 1.5, None),
        (362.203, 11.34, (1.53775, 74.7)),
        (-72.594, 5.13, None),
        (-88.137, 2.4, (1.834, 37.2)),
        (-164.636, 0.2, None),  # 10
        (117.221, 2.69, (1.85478, 24.8)),
        (53.665, 11.21, (1.43875, 94.7)),
        (885.689, 0.27, None),
        (142.405, 8.5, (1.76385, 48.5)),
        (-160.981, d15, None),  # 15
        (-2392.548, 8.01, (1.53775, 74.7)),
        (-98.279, d17, None),
        (-103.708, 1.75, (1.59522, 67.7)),
        (50.998, 5.19, None),
        (-72.795, 1.21, (1.43875, 94.7)),  # 20
        (101.257, 2.22, (1.85478, 24.8)),
        (309.355, d22, None),
        (-66.962, 1.21, (1.7725, 49.6)),
        (98.074, 1.79, (1.8081, 22.8)),
        (369.609, d25, None),  # 25
        (INF, 1.35, None),  # 26: stop
        (57.86, 4.74, (1.6968, 55.5)),
        (-108.296, d28, None),
        (78.011, 4.35, (1.76385, 48.5)),
        (-110.13, 0.27, None),  # 30
        (80.673, 6.11, (1.48749, 70.2)),
        (-38.048, 1.61, (2.00069, 25.5)),
        (75.769, 9.79, None),
        (82.145, 7.62, (1.58913, 61.1)),
        (-46.135, 0.54, None),  # 35
        (418.098, 5.65, (1.95906, 17.5)),
        (-61.96, 1.21, (1.8919, 37.1)),
        (-260.234, 17.12, None),
        (-97.408, 5.29, (1.43875, 94.7)),
        (-22.806, 1.35, (2.0033, 28.3)),  # 40
        (61.181, 0.94, None),
        (48.816, 6.45, (1.59522, 67.7)),
        (-66.688, 29.99, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11435564B2/embodiment-7")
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
