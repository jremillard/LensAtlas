"""US11835698B2/example-3: zoom lens, 12 elements, 28.84 to 60 mm, f/4.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d4, d12, d18, d20, d24
    1: (28.84, 4.12, 32.68, 51.44, 12.65, 0.99, 15.44, 19.7),
    2: (33.2, 4.12, 31.82, 38.63, 12.07, 1.93, 14.88, 21.65),
    3: (60.0, 4.12, 19.83, 3.1, 6.2, 5.63, 13.06, 35.51),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    21: (0.0, 1.79444e-05, 6.83669e-07, -4.55763e-09, 2.51149e-11, -4.71818e-14),
    22: (0.0, 1.15444e-05, 3.82825e-07, -1.42844e-09, 1.85804e-12, 2.26883e-14),
}  # fmt: skip


def rows(d4, d12, d18, d20, d24):
    """Surfaces 1 to 24: radius, thickness, (index, Abbe number)."""
    return [
        (-1261.978, 1.75, (1.83481, 42.7)),  # 1
        (29.403, 8.02, None),
        (33.753, 3.48, (1.92286, 20.9)),
        (47.518, d4, None),
        (435.648, 1.3, (1.84666, 23.8)),  # 5
        (88.348, 2.28, (1.883, 40.8)),
        (-113.328, 0.96, None),
        (44.314, 2.01, (1.7725, 49.6)),
        (193.879, 1.64, None),
        (77.542, 3.32, (1.497, 81.5)),  # 10
        (-42.143, 1.15, (1.744, 44.8)),
        (133.916, d12, None),
        (INF, 0.76, None),  # 13: stop
        (33.973, 1.15, (1.6398, 34.5)),
        (14.53, 6.17, (1.497, 81.5)),  # 15
        (-405.427, 0.15, None),
        (52.432, 2.78, (2.001, 29.1)),
        (299.093, d18, None),
        (37.718, 0.75, (1.54814, 45.8)),
        (13.807, d20, None),  # 20
        (-27.13, 2.3, (1.5311, 55.9)),
        (-24.677, 0.15, None),
        (INF, 1.0, (1.51633, 64.1)),
        (INF, d24, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11835698B2/example-3")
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
