"""US8325424B2/table-20: zoom lens, 8 elements, 5.146 to 29.106 mm, f/3.3 to 5.64. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8

POSITIONS = {  # focal length, F-number, half field, d3, d7, d13, d15, d17
    1: (5.1459, 3.30007, 39.6542, 0.5, 13.6634, 2.0228, 5.806, 0.514267),
    2: (12.2513, 4.13787, None, 6.8693, 4.901, 5.904, 6.4698, 0.489607),
    3: (29.1062, 5.6373, None, 13.9472, 1.45, 14.0872, 2.5563, 0.492005),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 8.25518e-06, 8.05537e-08, -1.83404e-09, 1.3619e-11),
    4: (0.0, 3.7637e-04, -5.5449e-06, 4.02068e-08, -8.60389e-11),
    5: (-3.69163, 2.59884e-03, -5.44387e-05, 1.45475e-06, -2.17379e-08),
    9: (-0.414883, -9.21666e-05, -2.91362e-07, 1.6043e-06, 2.49143e-07),
    14: (0.0, -1.24204e-04, 2.14219e-05, -1.13415e-06, 2.25228e-08),
}  # fmt: skip


def rows(d3, d7, d13, d15, d17):
    """Surfaces 1 to 17: radius, thickness, (index, Abbe number)."""
    return [
        (28.71329, 0.7, (2.0017, 20.6)),  # 1
        (19.42508, 2.8, (1.76802, 49.2)),
        (-115.2036, d3, None),
        (-21.87243, 0.9, (1.85976, 40.6)),
        (5.39818, 0.9244, None),  # 5
        (7.35762, 1.7, (1.94595, 18)),
        (16.90012, d7, None),
        (INF, 0.0, None),  # 8: stop
        (4.5509, 2.0, (1.85976, 40.6)),
        (32.15726, 0.75, (1.92286, 20.9)),  # 10
        (4.10556, 0.65, None),
        (28.55014, 1.7, (1.883, 40.8)),
        (-13.03525, d13, None),
        (-56.93994, 1.75, (1.77377, 47.2)),
        (-11.83795, d15, None),  # 15
        (INF, 1.0, (1.5168, 64.2)),
        (INF, d17, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8325424B2/table-20")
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
