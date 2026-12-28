"""US9915811B2/table-1: zoom lens, 17 elements, 28.7 to 43.87 mm, f/4.6. Optiland 0.7.1.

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
    1: (28.7, 4.6, 45.3, 24.418, 4.73, 23.162, 66.645154),
    2: (35.0, 4.6, 38.8, 15.585, 9.698, 15.301, 74.506711),
    3: (43.87, 4.6, 32.2, 8.631, 17.061, 5.816, 83.992219),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.0, 3.017e-06, -1.883e-10, 1.208e-12, -3.174e-15),
    29: (0.0, -3.441e-06, 1.181e-09, -3.217e-12, 3.495e-14),
}  # fmt: skip


def rows(d9, d17, d24, d32):
    """Surfaces 1 to 32: radius, thickness, (index, Abbe number)."""
    return [
        (70.143, 2.68, (1.755, 52.3)),  # 1
        (27.2, 0.28, (1.52972, 42.7)),
        (23.398, 9.81, None),
        (94.152, 1.65, (1.72916, 54.7)),
        (33.886, 8.63, None),  # 5
        (-111.219, 2.0, (1.618, 63.4)),
        (46.602, 6.05, None),
        (53.98, 7.5, (1.59551, 39.2)),
        (-137.448, d9, None),
        (49.645, 3.98, (1.57501, 41.5)),  # 10
        (193.56, 1.82, None),
        (89.353, 1.5, (1.8061, 33.3)),
        (28.082, 7.08, (1.51633, 64.1)),
        (-120.51, 5.863, None),
        (90.623, 3.4, (1.48749, 70.2)),  # 15
        (-144.997, 1.73, None),
        (INF, d17, None),  # 17: stop
        (-137.164, 1.5, (1.816, 46.6)),
        (32.237, 4.12, (1.68893, 31.1)),
        (-163.68, 1.64, None),  # 20
        (-131.661, 1.5, (1.834, 37.2)),
        (713.414, 0.3, None),
        (77.167, 1.67, (1.54814, 45.8)),
        (92.6, d24, None),
        (34.439, 5.59, (1.8, 29.9)),  # 25
        (-5000.0, 1.5, (1.801, 35)),
        (21.95, 11.54, (1.497, 81.6)),
        (-58.8, 0.75, None),
        (-3241.071, 0.2, (1.52972, 42.7)),
        (-3241.071, 1.5, (1.834, 37.2)),  # 30
        (33.728, 7.98, (1.48749, 70.2)),
        (-77.015, d32, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9915811B2/table-1")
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
