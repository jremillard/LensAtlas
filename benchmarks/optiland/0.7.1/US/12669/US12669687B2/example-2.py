"""US12669687B2/example-2: zoom lens, 14 elements, 28.8 to 68.8 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d2, d9, d16, d21, d23, d26
    1: (28.8, 2.88, 34.92, 0.85, 17.85, 7.91, 7.33, 7.45, 13.0),
    2: (49.0, 2.88, None, 14.36, 6.94, 4.82, 4.02, 10.76, 24.8),
    3: (68.8, 2.88, None, 23.61, 2.0, 3.27, 2.0, 12.79, 34.63),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    13: (0.0, -4.99308e-06, 9.56563e-11, 2.28657e-11, 6.19341e-13, 0.0),
    14: (0.0, -3.09477e-06, 9.21828e-09, -7.68728e-11, 9.48917e-13, 0.0),
    17: (0.0, -5.65839e-06, 5.09383e-08, 9.98074e-11, -5.71949e-13, 2.69551e-15),
    18: (0.0, 2.10447e-05, 4.37658e-08, 9.78884e-11, -3.21204e-13, 2.51468e-15),
}  # fmt: skip


def rows(d2, d9, d16, d21, d23, d26):
    """Surfaces 1 to 28: radius, thickness, (index, Abbe number)."""
    return [
        (64.109, 7.17, (1.497, 81.5)),  # 1
        (4538.818, d2, None),
        (110.231, 1.8, (1.59522, 67.7)),
        (21.806, 8.58, None),
        (-146.659, 1.5, (1.6134, 44.3)),  # 5
        (25.001, 4.89, (2.001, 29.1)),
        (94.515, 4.46, None),
        (-42.715, 1.3, (1.53775, 74.7)),
        (-130.569, d9, None),
        (INF, 1.8, None),  # 10: stop
        (33.675, 2.98, (1.59522, 67.7)),
        (92.568, 2.87, None),
        (75.661, 3.74, (1.58313, 59.4)),
        (-96.472, 3.66, None),
        (-28.115, 1.22, (1.77047, 29.7)),  # 15
        (-80.146, d16, None),
        (57.289, 5.74, (1.58313, 59.4)),
        (-37.418, 0.26, None),
        (956.173, 1.4, (1.85478, 24.8)),
        (71.298, 7.39, (1.59522, 67.7)),  # 20
        (-29.436, d21, None),
        (102.308, 1.0, (1.7847, 26.3)),
        (27.735, d23, None),
        (-323.671, 1.6, (1.755, 52.3)),
        (27.77, 5.39, (1.92286, 20.9)),  # 25
        (135.653, d26, None),
        (INF, 2.0, (1.544, 66.3)),
        (INF, 1.09, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12669687B2/example-2")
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
    # From surface 26, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[25:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
