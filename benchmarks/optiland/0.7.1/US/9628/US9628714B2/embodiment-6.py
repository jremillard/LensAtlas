"""US9628714B2/embodiment-6: zoom lens, 7 elements, 5.36 to 25.21 mm, f/2.06 to 6.1. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d5, d12
    1: (5.36, 2.06, 36.61, 18.78, 0.3, 4.51),
    2: (15.28, 5.0, 14.6, 4.29, 0.05, 16.73),
    3: (25.21, 6.1, 8.97, 1.41, -0.2, 28.95),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-754512000.0, -1.6888e-04, 3.88233e-06, -4.33771e-08, 1.8277e-10),
    2: (-2.03052, 4.27922e-04, -4.17442e-06, 1.23794e-07, -1.62488e-09),
    6: (-0.408747, -4.73185e-05, -1.46451e-06, 0.0, 0.0),
    7: (406.53, 1.60052e-05, -1.50489e-07, 0.0, 0.0),
    12: (89.9077, -1.37437e-04, -1.36274e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d5, d12):
    """Surfaces 1 to 16: radius, thickness, (index, Abbe number)."""
    return [
        (10240.325, 0.9, (1.84954, 40.1)),  # 1
        (6.228, 2.99, None),
        (13.714, 1.75, (1.92286, 18.9)),
        (34.779, d4, None),
        (INF, d5, None),  # 5: stop
        (7.354, 2.5, (1.7433, 49.3)),
        (328.278, 0.2, None),
        (5.806, 1.86, (1.4586, 90.2)),
        (27.018, 1.01, (2.0033, 28.3)),
        (3.939, 1.03, None),  # 10
        (11.099, 1.7, (1.6935, 53.2)),
        (-30.369, d12, None),
        (19.685, 1.7, (1.6968, 55.5)),
        (-1559.414, 3.55, None),
        (INF, 1.05, (1.51633, 64.1)),  # 15
        (INF, 0.5, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9628714B2/embodiment-6")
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
