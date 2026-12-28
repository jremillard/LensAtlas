"""US10663703B2/data-1: zoom lens, 18 elements, 28.9 to 67.9 mm, f/2.05 to 2.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d13, d21, d32
    1: (28.9, 2.05, 36.82, 4.2, 16.62, 6.11, 27.79),
    2: (42.99, 2.05, 26.72, 15.98, 8.94, 2.56, 35.08),
    3: (67.9, 2.06, 17.67, 29.54, 2.27, 0.95, 42.63),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, 5.10348e-06, -4.34457e-09, 1.37999e-11, -2.48862e-14, 2.63278e-17),
    13: (0.0, -1.62945e-06, -1.93301e-09, -6.21737e-12, 2.6659e-14, -4.35899e-17),
    18: (0.0, 2.55792e-06, -1.69292e-09, -2.2754e-12, 4.02496e-15, -2.17151e-18),
    28: (0.0, -4.41081e-05, 1.28044e-07, -2.10057e-10, -1.84393e-13, 8.43712e-16),
    29: (0.0, -3.0922e-05, 1.56402e-07, -2.8479e-10, 1.76646e-13, 2.07899e-16),
}  # fmt: skip


def rows(d5, d13, d21, d32):
    """Surfaces 1 to 32: radius, thickness, (index, Abbe number)."""
    return [
        (153.129, 2.1, (1.8081, 22.8)),  # 1
        (68.126, 9.2, (1.72916, 54.7)),
        (229.651, 0.15, None),
        (56.538, 8.42, (1.7725, 49.6)),
        (143.922, d5, None),  # 5
        (177.309, 1.5, (1.85135, 40.1)),
        (21.05, 9.92, None),
        (-48.645, 0.9, (1.76385, 48.5)),
        (25.647, 8.34, (1.85478, 24.8)),
        (-50.942, 2.34, None),  # 10
        (-31.481, 5.59, (1.51742, 52.4)),
        (-18.463, 1.2, (1.883, 40.8)),
        (-44.498, d13, None),
        (INF, 0.3, None),  # 14: stop
        (65.756, 4.12, (1.72916, 54.7)),  # 15
        (371.024, 0.15, None),
        (45.665, 9.76, (1.804, 46.6)),
        (-76.624, 3.63, None),
        (-51.901, 1.5, (1.738, 32.3)),
        (27.845, 8.48, (1.497, 81.5)),  # 20
        (510.252, d21, None),
        (39.711, 7.32, (1.43875, 94.7)),
        (-174.36, 0.15, None),
        (37.228, 7.09, (1.59522, 67.7)),
        (-104.496, 0.3, None),  # 25
        (87.786, 1.1, (1.69895, 30.1)),
        (31.012, 5.54, None),
        (-1000.0, 2.0, (1.854, 40.4)),
        (55.807, 1.31, None),
        (57.476, 1.2, (1.48749, 70.2)),  # 30
        (35.136, 5.66, (1.85025, 30.1)),
        (172.397, d32, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10663703B2/data-1")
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
