"""US9915811B2/table-26: zoom lens, 17 elements, 28.7 to 43.87 mm, f/4.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 17

POSITIONS = {  # focal length, F-number, half field, d9, d17, d24, d32
    1: (28.7, 4.6, 45.3, 23.113, 4.67, 24.124, 65.850293),
    2: (35.0, 4.6, 38.9, 13.673, 9.374, 15.796, 74.177394),
    3: (43.87, 4.6, 32.3, 6.142, 16.484, 5.82, 84.152984),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.0, 2.945e-06, 5.941e-10, -7.814e-14, -1.062e-15),
    29: (0.0, -3.313e-06, 8.377e-10, 6.548e-13, 2.894e-14),
}  # fmt: skip


def rows(d9, d17, d24, d32):
    """Surfaces 1 to 32: radius, thickness, (index, Abbe number)."""
    return [
        (69.709, 2.05, (1.816, 46.6)),  # 1
        (27.2, 0.2, (1.52972, 42.7)),
        (23.155, 11.24, None),
        (80.081, 1.65, (1.72916, 54.7)),
        (34.215, 9.2, None),  # 5
        (-98.912, 1.65, (1.618, 63.4)),
        (50.268, 4.76, None),
        (53.858, 8.75, (1.6134, 44.3)),
        (-139.418, d9, None),
        (56.72, 4.15, (1.54814, 45.8)),  # 10
        (416.325, 3.23, None),
        (125.462, 1.5, (1.8, 29.9)),
        (27.385, 6.79, (1.60342, 38)),
        (-198.527, 5.968, None),
        (77.525, 3.68, (1.497, 81.6)),  # 15
        (-124.041, 1.64, None),
        (INF, d17, None),  # 17: stop
        (-184.268, 1.5, (1.83481, 42.7)),
        (35.239, 3.64, (1.68893, 31.1)),
        (-726.166, 1.67, None),  # 20
        (-140.451, 1.5, (1.738, 32.3)),
        (92.902, 1.05, None),
        (99.582, 2.41, (1.80518, 25.4)),
        (-571.932, d24, None),
        (33.853, 5.62, (1.79952, 42.2)),  # 25
        (INF, 1.5, (1.83481, 42.7)),
        (21.985, 11.55, (1.497, 81.6)),
        (-56.304, 0.75, None),
        (-1045.712, 0.2, (1.52972, 42.7)),
        (-1045.712, 1.5, (1.834, 37.2)),  # 30
        (35.798, 7.54, (1.48749, 70.2)),
        (-86.473, d32, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9915811B2/table-26")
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
