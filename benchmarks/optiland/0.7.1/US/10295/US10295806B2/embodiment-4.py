"""US10295806B2/embodiment-4: zoom lens, 18 elements, 18.54 to 101.76 mm, f/4.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 19

POSITIONS = {  # focal length, F-number, half field, d13, d18, d19, d24, d27
    1: (18.54, 4.12, 38.6, 1.0, 36.53, 24.21, 2.79, 20.31),
    2: (56.09, 4.12, 14.78, 28.34, 9.19, 16.9, 15.03, 15.37),
    3: (101.76, 4.12, 8.28, 35.17, 2.36, 2.97, 25.59, 18.74),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (9.60256, 9.02841e-07, 6.57246e-10, -2.34864e-12, 3.36885e-15, -2.34122e-18, 6.42583e-22, -2.10451e-26),
    8: (-71.9297, -4.48892e-07, 1.30222e-09, -2.14328e-12, 1.12728e-15, 6.02779e-19, -6.86578e-22, -3.24205e-25),
    20: (3.22915, -7.43684e-06, -1.64141e-08, -4.8777e-11, -4.23427e-14, -2.24623e-16, -3.93621e-18, 6.48189e-21),
    21: (162.572, 6.39763e-06, 5.31874e-10, -4.5404e-11, 1.44685e-13, -5.92999e-16, 5.71689e-19, -1.89487e-20),
}  # fmt: skip


def rows(d13, d18, d19, d24, d27):
    """Surfaces 1 to 34: radius, thickness, (index, Abbe number)."""
    return [
        (142.107, 2.97, (1.7725, 49.6)),  # 1
        (30.833, 19.23, None),
        (-214.418, 2.25, (1.63854, 55.4)),
        (193.318, 0.17, None),
        (61.723, 6.53, (1.84666, 23.8)),  # 5
        (125.558, 1.26, None),
        (97.08, 5.98, (1.58313, 59.4)),
        (-189.724, 11.66, None),
        (245.465, 1.71, (1.8, 29.8)),
        (35.31, 9.71, (1.497, 81.5)),  # 10
        (-162.533, 0.17, None),
        (65.776, 8.03, (1.63854, 55.4)),
        (-77.715, d13, None),
        (-91.062, 0.99, (1.83481, 42.7)),
        (28.912, 3.84, None),  # 15
        (-42.067, 1.19, (1.497, 81.5)),
        (30.945, 3.61, (1.85478, 24.8)),
        (474.495, d18, None),
        (INF, d19, None),  # 19: stop
        (34.929, 5.84, (1.58313, 59.4)),  # 20
        (188.561, 7.42, None),
        (62.689, 1.29, (2.00069, 25.5)),
        (32.976, 6.65, (1.48749, 70.2)),
        (-41.767, d24, None),
        (-110.109, 3.39, (1.95906, 17.5)),  # 25
        (-27.76, 1.09, (1.85478, 24.8)),
        (110.961, d27, None),
        (155.225, 3.89, (1.48749, 70.2)),
        (-71.77, 12.4, None),
        (56.836, 6.63, (1.497, 81.5)),  # 30
        (-39.229, 1.25, (1.91082, 35.3)),
        (-795.036, 39.61, None),
        (INF, 2.39, (1.51633, 64.1)),
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10295806B2/embodiment-4")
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
    # From surface 32, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[31:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
