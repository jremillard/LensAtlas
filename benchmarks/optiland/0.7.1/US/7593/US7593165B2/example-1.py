"""US7593165B2/example-1: zoom lens, 11 elements, 5.045 to 58.729 mm, f/2.85 to 3.71. Optiland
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

POSITIONS = {  # focal length, F-number, half field, d5, d11, d17, d19, d23
    1: (5.045, 2.85, 38.671, 0.5, 22.9742, 1.8999, 3.2241, 1.201119),
    2: (17.457, 3.675, None, 13.325, 8.4067, 4.8632, 5.6089, 1.200969),
    3: (58.729, 3.71, None, 25.5846, 2.0879, 3.8758, 6.9544, 1.19975),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (0.0, -1.2187e-04, -2.8444e-06, 3.0018e-07, -1.2141e-08),
    18: (0.0, -4.9561e-04, 4.569e-05, -3.7376e-06, 1.354e-07),
    19: (0.0, -5.1491e-04, 1.1034e-04, -1.1945e-05, 4.49e-07),
    20: (0.0, 7.4489e-04, 4.3708e-05, -1.547e-06, 3.0185e-08),
    21: (0.0, 6.3073e-04, 4.5911e-05, -1.5436e-06, 4.7787e-08),
}  # fmt: skip


def rows(d5, d11, d17, d19, d23):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (49.749, 1.5, (1.84666, 23.78)),  # 1
        (26.496, 4.76, (1.48749, 70.45)),
        (452.582, 0.1, None),
        (26.644, 3.3, (1.8042, 46.49)),
        (83.835, d5, None),  # 5
        (36.603, 0.9, (1.883, 40.8)),
        (8.6, 4.3, None),
        (-16.472, 0.7, (1.72916, 54.66)),
        (12.459, 1.3, None),
        (15.204, 2.0, (1.92286, 20.88)),  # 10
        (77.446, d11, None),
        (INF, 0.1, None),  # 12: stop
        (17.629, 1.6, (1.8061, 40.71)),
        (-60.832, 2.3, None),
        (20.004, 2.0, (1.84666, 23.78)),  # 15
        (7.873, 3.1, (1.5168, 64.2)),
        (-11.795, d17, None),
        (20.184, 2.3, (1.607, 27.1)),
        (5.706, d19, None),
        (32.453, 3.5, (1.53048, 55.72)),  # 20
        (-11.189, 3.437, None),
        (INF, 1.1, (1.5168, 64.2)),
        (INF, d23, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7593165B2/example-1")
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
    out[f"bf_{position}"] = paraxial_focus(lens)
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
