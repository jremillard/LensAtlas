"""US8675278B2/embodiment-2: zoom lens, 12 elements, 4.3 to 81 mm, f/3.6 to 6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d6, d12, d20, d24, d28
    1: (4.3, 3.6, 45.5, 0.3, 16.091, 5.322, 4.218, 0.589227),
    2: (19.0, 5.1, 11.5, 15.673, 4.829, 8.344, 10.574, 0.58976),
    3: (81.0, 6.0, 2.9, 27.842, 0.9, 18.769, 2.18, 0.587239),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, -4.412e-05, -3.369e-06, -1.196e-07, -2.525e-09),
    12: (0.0, -1.891e-04, -1.545e-06, -2.66e-07, 0.0),
    14: (-1.0, -6.681e-05, 1.573e-05, -2.463e-06, -8.772e-08),
    15: (0.0, 1.404e-05, 2.323e-05, -3.687e-06, 0.0),
    21: (0.0, -1.759e-04, 3.094e-05, -2.478e-06, 6.587e-08),
    22: (0.0, 9.488e-04, -5.478e-05, -1.253e-06, 7.19e-08),
    23: (0.0, 1.048e-03, -7.612e-05, 1.25e-06, 0.0),
}  # fmt: skip


def rows(d6, d12, d20, d24, d28):
    """Surfaces 1 to 28: radius, thickness, (index, Abbe number)."""
    return [
        (41.562, 0.85, (2.001, 29.1)),  # 1
        (27.073, 0.25, None),
        (28.703, 3.2, (1.4586, 90.2)),
        (-397.212, 0.1, None),
        (24.461, 2.75, (1.59282, 68.6)),  # 5
        (152.531, d6, None),
        (192.68, 0.7, (1.83481, 42.7)),
        (5.175, 2.6, None),
        (-32.628, 0.7, (1.755, 52.3)),
        (7.453, 0.1, None),  # 10
        (7.353, 1.92, (1.82115, 24.1)),
        (-1000.0, d12, None),
        (INF, 0.6, None),  # 13: stop
        (7.563, 1.28, (1.55332, 71.7)),
        (-56.223, 0.1, None),  # 15
        (6.985, 1.6, (1.48749, 70.4)),
        (-17.726, 0.65, (2.00069, 25.5)),
        (-39.42, 0.1, None),
        (7.924, 0.6, (1.91082, 35.2)),
        (4.195, d20, None),  # 20
        (13.29, 2.46, (1.54358, 55.7)),
        (-12.965, 0.1, None),
        (-11.488, 0.7, (1.60641, 27.2)),
        (-46.28, d24, None),
        (INF, 0.3, (1.5168, 64.2)),  # 25
        (INF, 0.56, None),
        (INF, 0.5, (1.5168, 64.2)),
        (INF, d28, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8675278B2/embodiment-2")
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
