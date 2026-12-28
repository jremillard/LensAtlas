"""US9146388B2/example-5: zoom lens, 16 elements, 4.1 to 205.01 mm, f/1.85 to 4.95. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d7, d14, d22, d25
    1: (4.1, 1.85, 36.17, 0.5, 46.17, 1.36, 2.0),
    2: (53.68, 3.8, 3.2, 31.47, 9.33, 6.56, 2.66),
    3: (205.01, 4.95, 0.84, 39.22, 0.6, 0.99, 9.23),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0701709, -3.90826e-07, -3.127e-10, 2.28127e-14, 0.0),
    16: (0.372057, -1.1105e-05, 5.67072e-08, 1.36918e-09, -9.50135e-12),
    17: (0.0, 1.26977e-04, 1.9863e-07, 0.0, 0.0),
    22: (-2.73027, 9.65593e-05, 6.44004e-07, 0.0, 0.0),
    28: (5.77093, -1.45305e-04, 4.45854e-06, -1.14937e-07, 0.0),
}  # fmt: skip


def rows(d7, d14, d22, d25):
    """Surfaces 1 to 32: radius, thickness, (index, Abbe number)."""
    return [
        (53.222, 1.2, (1.80518, 25.4)),  # 1
        (39.278, 5.57, (1.43875, 94.9)),
        (302.358, 0.12, None),
        (43.975, 4.17, (1.43875, 94.9)),
        (188.207, 0.12, None),  # 5
        (43.669, 3.02, (1.4971, 81.6)),
        (104.636, d7, None),
        (59.65, 0.4, (1.95375, 32.3)),
        (7.154, 4.38, None),
        (-27.723, 0.35, (1.883, 40.8)),  # 10
        (32.799, 0.19, None),
        (14.195, 1.63, (2.10205, 16.8)),
        (125.415, 0.35, (1.883, 40.8)),
        (23.609, d14, None),
        (INF, 1.0, None),  # 15: stop
        (12.547, 3.88, (1.55332, 71.7)),
        (-135.531, 0.15, None),
        (10.103, 2.39, (1.4971, 81.6)),
        (14.67, 0.5, (1.84666, 23.9)),
        (7.97, 0.98, None),  # 20
        (9.559, 3.4, (1.4971, 81.6)),
        (-18.111, d22, None),
        (-1163.591, 0.95, (1.95906, 17.5)),
        (-17.454, 0.45, (1.883, 40.8)),
        (8.855, d25, None),  # 25
        (INF, 7.5, (1.6968, 55.5)),
        (INF, 2.36, None),
        (21.027, 2.62, (1.4971, 81.6)),
        (-6.38, 0.45, (2.001, 29.1)),
        (-8.901, 4.97, None),  # 30
        (INF, 1.44, (1.51633, 64.1)),
        (INF, 0.5, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9146388B2/example-5")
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
    # From surface 30, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[29:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
