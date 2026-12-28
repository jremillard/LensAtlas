"""US8169714B2/example-2: zoom lens, 11 elements, 9.18 to 17.64 mm, f/4.08 to 5.77. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d6, d21
    1: (9.18, 4.08, 52.95, 23.825, 14.981),
    2: (17.64, 5.77, 32.05, 1.526, 28.099),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (224.787, 5.577e-05, -2.794e-07, 6.255e-10, -6.712e-13, 0.0),
    2: (-0.319, 1.256e-05, 2.775e-07, -5.365e-09, -1.023e-11, 8.892e-14),
    20: (1.671, -9.687e-06, 6.555e-07, -5.731e-10, 4.395e-12, 0.0),
    21: (-4.8048, 4.627e-05, 3.683e-07, 3.16e-09, 3.753e-12, 0.0),
}  # fmt: skip


def rows(d6, d21):
    """Surfaces 1 to 21: radius, thickness, (index, Abbe number)."""
    return [
        (259.881, 2.862, (1.8061, 40.92)),  # 1
        (12.09, 6.66, None),
        (-129.165, 1.514, (1.72, 46.02)),
        (16.241, 3.975, None),
        (26.845, 4.244, (1.7552, 27.51)),  # 5
        (-84.436, d6, None),
        (200.319, 1.488, (1.72, 43.69)),
        (-52.917, 3.145, None),
        (INF, 1.019, None),  # 9: stop
        (11.325, 1.699, (1.717, 47.92)),  # 10
        (16.811, 2.012, None),
        (15.96, 3.119, (1.497, 81.54)),
        (-24.642, 0.215, None),
        (-27.181, 2.085, (1.883, 40.76)),
        (8.486, 4.355, (1.4875, 70.23)),  # 15
        (485.707, 0.2, None),
        (16.881, 7.652, (1.4875, 70.23)),
        (-10.733, 1.0, (1.8061, 40.92)),
        (289.247, 2.011, None),
        (35.05, 5.388, (1.7432, 49.34)),  # 20
        (-42.199, d21, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8169714B2/example-2")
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
