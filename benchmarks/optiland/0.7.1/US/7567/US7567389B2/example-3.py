"""US7567389B2/example-3: zoom lens, 10 elements, 3.753 to 18.013 mm, f/3.5 to 5.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d4, d7, d10, d16, d18, d22
    1: (3.753, 3.5, 38.631, 6.8468, 0.4, 7.4468, 2.9405, 1.536, 0.499689),
    2: (8.256, 4.654, 18.46, 3.9082, 3.3385, 4.5082, 1.0569, 6.3581, 0.499946),
    3: (18.013, 5.9, 8.801, 0.4, 6.8468, 1.0, 0.6097, 10.3135, 0.50014),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -3.5267e-04, -6.063e-06, 1.5229e-07, -7.8519e-09),
    5: (0.0, -3.8532e-04, -5.7198e-06, 4.0356e-07, -1.8697e-08),
    12: (0.0, 5.589e-04, 3.5832e-04, -2.6362e-05, 1.5011e-05),
    13: (0.0, 3.0385e-03, 6.2078e-04, -1.024e-04, 3.6057e-05),
    17: (0.0, -4.0085e-05, -1.0538e-03, 5.6124e-04, -6.623e-05),
    18: (0.0, -8.6847e-04, -1.389e-03, 6.4881e-04, -7.5523e-05),
    19: (0.0, 9.7048e-04, 3.9517e-04, -3.4571e-05, 5.2643e-07),
    20: (0.0, 4.2109e-03, 4.7605e-04, -5.4495e-05, 1.1656e-06),
}  # fmt: skip


def rows(d4, d7, d10, d16, d18, d22):
    """Surfaces 1 to 22: radius, thickness, (index, Abbe number)."""
    return [
        (39.054, 0.7, (1.8047, 40.95)),  # 1
        (6.339, 2.5, None),
        (INF, 7.9, (1.90366, 31.31)),
        (INF, d4, None),
        (8.648, 2.25, (1.58913, 61.24)),  # 5
        (-8.99, 0.4, (1.84666, 23.78)),
        (-11.441, d7, None),
        (-11.953, 0.4, (1.757, 47.73)),
        (4.521, 1.05, (1.92286, 20.88)),
        (8.746, d10, None),  # 10
        (INF, 0.5, None),  # 11: stop
        (4.395, 1.45, (1.62263, 58.19)),
        (-14.674, 0.52, None),
        (11.051, 0.4, (1.84666, 23.78)),
        (2.504, 1.65, (1.6398, 34.57)),  # 15
        (10.529, d16, None),
        (12.788, 0.7, (1.53048, 55.72)),
        (3.764, d18, None),
        (-40.281, 1.75, (1.607, 27.1)),
        (-5.153, 0.66, None),  # 20
        (INF, 0.5, (1.5168, 64.2)),
        (INF, d22, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7567389B2/example-3")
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
