"""US8953251B2/example-2: zoom lens, 13 elements, 5.22 to 88.67 mm, f/3.46 to 6.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 18

POSITIONS = {  # focal length, F-number, half field, d5, d11, d15, d24, d26, d28
    1: (5.22, 3.46, 32.84, 0.55, 6.36, 18.27, 3.13, 10.41, 5.11),
    2: (15.21, 4.29, 14.29, 7.56, 0.75, 8.37, 13.03, 6.41, 9.11),
    3: (88.67, 6.08, 2.5, 17.07, 0.74, 0.42, 20.98, 11.87, 3.65),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.137037, -1.21694e-04, -2.46723e-07, -2.29008e-08, -4.8284e-10),
    16: (0.353907, -1.71593e-04, 4.83183e-06, -2.00888e-07, -6.58057e-10),
    17: (0.0, -3.96853e-06, 6.51084e-06, -2.6972e-07, 0.0),
    21: (0.0, 1.75475e-04, 4.87085e-06, 1.4282e-08, 1.03278e-09),
}  # fmt: skip


def rows(d5, d11, d15, d24, d26, d28):
    """Surfaces 1 to 32: radius, thickness, (index, Abbe number)."""
    return [
        (55.25, 0.88, (2.00069, 25.5)),  # 1
        (19.865, 4.75, (1.48749, 70.2)),
        (-114.524, 0.06, None),
        (20.305, 2.63, (1.883, 40.8)),
        (154.202, d5, None),  # 5
        (376.132, 0.81, (1.85135, 40.1)),
        (6.336, 3.5, None),
        (-11.8, 0.5, (1.883, 40.8)),
        (66.529, 0.19, None),
        (21.573, 1.88, (1.95906, 17.5)),  # 10
        (-39.247, d11, None),
        (INF, 8.38, (1.834, 37.2)),
        (INF, 1.25, None),
        (-23.619, 0.5, (1.48749, 70.2)),
        (-70.831, d15, None),  # 15
        (10.724, 2.63, (1.55332, 71.7)),
        (-37.728, 1.0, None),
        (INF, 1.25, None),  # 18: stop
        (9.025, 0.63, (1.90366, 31.3)),
        (7.221, 2.25, None),  # 20
        (112.601, 4.0, (1.58313, 59.4)),
        (-5.531, 0.5, (1.83481, 42.7)),
        (-14.093, 0.75, None),
        (INF, d24, None),
        (-77.506, 0.5, (1.80518, 25.4)),  # 25
        (45.811, d26, None),
        (17.841, 2.63, (1.60311, 60.6)),
        (-43.264, d28, None),
        (INF, 0.38, (1.51633, 64.1)),
        (INF, 1.63, None),  # 30
        (INF, 0.63, (1.51633, 64.1)),
        (INF, 0.5, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8953251B2/example-2")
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
