"""US9915811B2/table-55: zoom lens, 17 elements, 28.7 to 43.87 mm, f/4.6. Optiland 0.7.1.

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
    1: (28.7, 4.6, 45.3, 21.417, 4.96, 25.165, 67.224821),
    2: (35.0, 4.6, 39.0, 12.373, 8.299, 16.21, 76.181258),
    3: (43.87, 4.6, 32.5, 5.438, 13.793, 5.816, 86.57571),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.0, 2.883e-06, -8.451e-10, -3.721e-13, -2.515e-15),
    29: (0.0, -3.131e-06, -4.836e-10, 2.992e-12, 1.824e-14),
}  # fmt: skip


def rows(d9, d17, d24, d32):
    """Surfaces 1 to 32: radius, thickness, (index, Abbe number)."""
    return [
        (61.215, 2.05, (1.804, 46.6)),  # 1
        (27.2, 0.2, (1.52972, 42.7)),
        (22.791, 7.42, None),
        (48.604, 1.65, (1.755, 52.3)),
        (26.347, 10.51, None),  # 5
        (-78.561, 1.8, (1.618, 63.4)),
        (49.1, 6.05, None),
        (55.131, 8.67, (1.60562, 43.7)),
        (-129.547, d9, None),
        (55.088, 4.36, (1.54072, 47.2)),  # 10
        (234.815, 2.15, None),
        (135.804, 1.5, (1.8, 29.9)),
        (28.463, 7.03, (1.59551, 39.2)),
        (-139.912, 6.058, None),
        (70.833, 3.73, (1.497, 81.6)),  # 15
        (-141.899, 1.71, None),
        (INF, d17, None),  # 17: stop
        (-93.73, 1.5, (1.83481, 42.7)),
        (37.144, 4.69, (1.58144, 40.7)),
        (-59.43, 0.8, None),  # 20
        (-168.561, 1.5, (1.83481, 42.7)),
        (62.147, 0.94, None),
        (59.027, 2.5, (1.80518, 25.4)),
        (405.068, d24, None),
        (34.602, 6.82, (1.80518, 25.4)),  # 25
        (INF, 1.5, (1.8, 29.9)),
        (21.95, 11.44, (1.497, 81.6)),
        (-61.136, 0.8, None),
        (-3333.333, 0.2, (1.52972, 42.7)),
        (-3333.333, 1.5, (1.801, 35)),  # 30
        (32.929, 7.59, (1.48749, 70.2)),
        (-98.355, d32, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9915811B2/table-55")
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
