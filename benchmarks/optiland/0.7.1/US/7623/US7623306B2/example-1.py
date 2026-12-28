"""US7623306B2/example-1: zoom lens, 9 elements, 5.12 to 49.23 mm, f/3.3 to 6.01. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d3, d8, d14, d16
    1: (5.12, 3.3, 39.925, 0.3, 15.57, 1.79, 4.84),
    2: (8.91, 4.46, 23.83, 3.39, 11.93, 8.63, 3.63),
    3: (15.95, 5.52, 13.585, 8.76, 8.95, 13.56, 2.97),
    4: (28.33, 6.25, 7.855, 14.0, 5.85, 16.65, 3.03),
    5: (49.23, 6.01, 4.525, 18.86, 1.47, 15.73, 3.39),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 9.98895e-06, -1.42502e-08, 1.40262e-10, -7.7986e-13),
    4: (0.0, 1.42993e-05, -3.36962e-06, 6.97681e-08, -5.69362e-10),
    5: (0.028, 2.04098e-04, -1.50503e-06, 1.91466e-07, -1.44606e-08),
    8: (0.104, -3.08161e-04, -3.71109e-06, 1.80523e-07, 0.0),
    10: (0.0, -4.81405e-04, 6.75956e-06, -4.2443e-07, 3.05963e-07),
    11: (0.0, 1.00467e-03, 4.70567e-05, -1.92213e-06, 8.59706e-07),
    15: (0.163, 1.85121e-05, 4.98422e-06, -8.22837e-07, 1.70212e-08),
    16: (0.027, 3.00013e-05, 1.96174e-06, -7.90283e-07, 1.7106e-08),
}  # fmt: skip


def rows(d3, d8, d14, d16):
    """Surfaces 1 to 20: radius, thickness, (index, Abbe number)."""
    return [
        (24.303, 0.6, (1.94595, 17.98)),  # 1
        (20.214, 3.76, (1.59201, 67.02)),
        (-81.89, d3, None),
        (-126.121, 0.8, (1.85135, 40.1)),
        (7.298, 2.55, None),  # 5
        (-47.821, 1.82, (1.94595, 17.98)),
        (-12.243, 0.7, (1.77377, 47.17)),
        (1048.205, d8, None),
        (INF, 0.0, None),  # 9: stop
        (4.74, 2.61, (1.59201, 67.02)),  # 10
        (-24.526, 0.1, None),
        (8.362, 1.56, (1.497, 81.54)),
        (-11.267, 0.42, (1.62004, 36.26)),
        (3.425, d14, None),
        (23.304, 2.94, (1.58913, 61.14)),  # 15
        (-14.592, d16, None),
        (INF, 0.4, (1.54771, 62.84)),
        (INF, 0.5, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.37, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7623306B2/example-1")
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
    # From surface 16, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[15:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
