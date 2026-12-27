"""US7969661B2/example-2: zoom lens, 10 elements, 14.24 to 41.25 mm, f/3.64 to 5.77. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d7, d17
    1: (14.24, 3.64, 41.6, 32.663, 12.807),
    2: (24.42, 4.49, None, 13.035, 24.506),
    3: (41.25, 5.77, None, 1.832, 43.973),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.4661, -1.1971e-05, -8.1617e-08, 2.2803e-10, -1.8905e-12),
    18: (-6.7655, 6.2372e-05, 2.9966e-07, -1.9333e-09, 0.0),
    19: (-4.9999, 8.7669e-05, 3.2082e-07, -1.5923e-09, -6.2892e-13),
}  # fmt: skip


def rows(d7, d17):
    """Surfaces 1 to 21: radius, thickness, (index, Abbe number)."""
    return [
        (146.182, 1.95, (1.7725, 49.6)),  # 1
        (14.997, 0.2, (1.5194, 51.94)),
        (12.346, 6.068, None),
        (63.423, 1.5, (1.6968, 55.53)),
        (36.384, 1.051, None),  # 5
        (22.408, 3.147, (1.84666, 23.78)),
        (40.445, d7, None),
        (22.598, 2.635, (1.83481, 42.71)),
        (INF, 3.257, None),
        (INF, 0.9, None),  # 10: stop
        (18.271, 4.3, (1.497, 81.54)),
        (-20.672, 1.147, (1.90366, 31.32)),
        (18.683, 4.903, None),
        (253.605, 1.966, (1.6968, 55.53)),
        (-32.861, 0.199, None),  # 15
        (150.067, 2.122, (1.58144, 40.75)),
        (-51.731, d17, None),
        (-28.645, 2.2, (1.52542, 55.78)),
        (-26.458, 11.3, None),
        (INF, 4.082, (1.51633, 64.14)),  # 20
        (INF, 0.745, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7969661B2/example-2")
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
    # From surface 19, the last one with power.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(thickness for _, thickness, _ in table[18:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
