"""US8243371B2/table-9: zoom lens, 11 elements, 3.6 to 63 mm, f/3.1 to 5.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d6, d12, d18, d22, d26
    1: (3.6, 3.1, 43.8, 0.42, 12.591, 2.5, 2.737, 0.508233),
    2: (14.1, 4.9, 12.1, 11.159, 5.495, 8.114, 5.126, 0.506985),
    3: (63.0, 5.5, 2.8, 22.091, 1.1, 11.84, 1.8, 0.5016),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, -1.381e-03, -1.935e-05, -2.224e-06, 0.0),
    12: (0.0, -1.075e-03, -1.999e-06, -2.218e-06, 0.0),
    14: (-1.0, -1.774e-04, 1.765e-04, -2.021e-05, 0.0),
    15: (0.0, 5.132e-04, 1.991e-04, -2.629e-05, 0.0),
    19: (0.0, 3.729e-04, 7.916e-05, -1.644e-06, 0.0),
    20: (0.0, 3.812e-03, -2.279e-04, 9.876e-06, -1.867e-07),
    21: (0.0, 3.073e-03, -2.291e-04, 5.125e-06, 0.0),
}  # fmt: skip


def rows(d6, d12, d18, d22, d26):
    """Surfaces 1 to 26: radius, thickness, (index, Abbe number)."""
    return [
        (29.51, 0.78, (2.001, 29.1)),  # 1
        (19.466, 0.577, None),
        (23.9, 2.011, (1.4586, 90.2)),
        (150.091, 0.1, None),
        (18.919, 2.438, (1.59282, 68.6)),  # 5
        (INF, d6, None),
        (115.785, 0.55, (1.883, 40.8)),
        (5.647, 1.735, None),
        (-26.002, 0.55, (1.7725, 49.6)),
        (6.345, 0.1, None),  # 10
        (5.481, 1.2, (2.00178, 19.3)),
        (13.526, d12, None),
        (INF, 0.6, None),  # 13: stop
        (4.03, 1.349, (1.497, 81.6)),
        (-10.247, 0.1, None),  # 15
        (3.316, 1.23, (1.48749, 70.4)),
        (7.176, 0.5, (1.90366, 31.3)),
        (2.378, d18, None),
        (30.786, 1.803, (1.54358, 55.7)),
        (-6.857, 0.05, None),  # 20
        (-10.965, 0.55, (1.6355, 23.9)),
        (-24.55, d22, None),
        (INF, 0.3, (1.5168, 64.2)),
        (INF, 0.64, None),
        (INF, 0.5, (1.5168, 64.2)),  # 25
        (INF, d26, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8243371B2/table-9")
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
