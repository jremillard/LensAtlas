"""US10502937B2/example-5: zoom lens, 13 elements, 3.65 to 52.666 mm, f/1.63 to 4.55. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d5, d11, d12, d17, d19, d26
    1: (3.65, 1.632, 48.85, 0.603, 37.203, 24.545, 1.891, 7.444, 3.501239),
    2: (12.992, 2.7, None, 21.952, 15.854, 10.467, 6.392, 17.021, 3.501674),
    3: (52.666, 4.55, None, 36.81, 0.996, 1.276, 25.644, 6.96, 3.498945),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (0.0, 2.1442e-04, -6.7628e-06, 7.8379e-08, -4.3245e-10, 8.9576e-13),
    9: (0.0, 2.1161e-05, -6.7283e-06, 8.0061e-08, -3.6146e-10, 1.3238e-13),
    13: (0.0, -1.9429e-05, 2.5853e-07, -3.0991e-09, 1.5612e-11, 0.0),
    14: (0.0, 1.8155e-05, 3.4291e-07, -4.9516e-09, 2.7105e-11, 0.0),
    18: (0.0, 2.6163e-04, -8.5542e-06, 9.0393e-08, 3.4898e-10, 0.0),
    19: (0.0, 2.2932e-04, -8.2385e-06, 1.3535e-09, 2.2109e-09, 0.0),
    20: (0.0, -4.4389e-06, 4.293e-07, -3.0414e-08, 4.359e-10, 0.0),
    21: (0.0, 3.645e-04, -2.4905e-06, -9.7499e-10, 4.6858e-10, 0.0),
}  # fmt: skip


def rows(d5, d11, d12, d17, d19, d26):
    """Surfaces 1 to 26: radius, thickness, (index, Abbe number)."""
    return [
        (199.306, 1.399, (1.8, 29.84)),  # 1
        (32.031, 9.078, (1.497, 81.54)),
        (851.036, 0.142, None),
        (41.945, 5.484, (1.883, 40.76)),
        (447.322, d5, None),  # 5
        (379.186, 0.804, (1.72916, 54.68)),
        (10.43, 6.056, None),
        (-47.652, 0.7, (1.85135, 40.1)),
        (13.546, 2.67, None),
        (41.658, 3.435, (2.00069, 25.46)),  # 10
        (-59.189, d11, None),
        (INF, d12, None),  # 12: stop
        (16.453, 3.782, (1.8061, 40.88)),
        (-327.73, 3.188, None),
        (29.515, 0.548, (2.0033, 28.27)),  # 15
        (9.664, 7.671, (1.59282, 68.63)),
        (-35.054, d17, None),
        (-90.511, 0.579, (1.59201, 67.02)),
        (10.214, d19, None),
        (10.59, 5.579, (1.497, 81.54)),  # 20
        (-23.498, 0.485, None),
        (292.471, 0.78, (2.0033, 28.27)),
        (8.983, 5.674, (1.755, 52.32)),
        (-18.709, 1.124, None),
        (INF, 0.5, (1.51633, 64.14)),  # 25
        (INF, d26, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10502937B2/example-5")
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
    # From surface 24, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[23:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
