"""US8885265B2/embodiment-2: zoom lens, 6 elements, 5.302 to 19.398 mm, f/3.11 to 6.69. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d11, d13, d15
    1: (5.302, 3.10958, 36.8818, 12.3513, 3.6513, 3.3169, 0.406679),
    2: (10.2004, 4.39106, None, 4.8337, 8.7411, 2.9894, 0.37181),
    3: (19.3981, 6.69321, None, 0.6911, 17.3168, 3.3117, 0.305789),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 7.82205e-06, -4.3068e-05, 3.4424e-06, -1.52562e-07, 5.29615e-09),
    4: (0.0, -2.81956e-04, -6.23817e-05, 6.01554e-06, -3.2292e-07, 9.29765e-09),
    8: (0.0, -8.10572e-04, -1.14167e-04, -7.69913e-06, 3.43056e-06, -6.21132e-07),
    11: (0.0, 3.16466e-05, -1.69018e-04, -2.59097e-05, -9.78559e-06, -9.81571e-13),
    12: (0.0, 1.56782e-04, -6.22995e-05, 1.66044e-05, -1.16489e-06, 2.54479e-08),
    13: (0.0, 1.11937e-03, -2.38359e-04, 3.37368e-05, -1.92341e-06, 3.76901e-08),
}  # fmt: skip


def rows(d4, d11, d13, d15):
    """Surfaces 1 to 15: radius, thickness, (index, Abbe number)."""
    return [
        (-76.804, 0.3, (1.72916, 54.7)),  # 1
        (5.9029, 1.7513, None),
        (11.0086, 1.3487, (1.6069, 27)),
        (46.4902, d4, None),
        (INF, -0.2, None),  # 5: stop
        (6.1666, 1.2354, (1.497, 81.6)),
        (-16.3417, 0.2, None),
        (4.1953, 1.1533, (1.52996, 55.8)),
        (10.5189, 0.4826, None),
        (8.9859, 0.6, (1.6069, 27)),  # 10
        (2.8485, d11, None),
        (128.5591, 1.659, (1.52996, 55.8)),
        (-10.754, d13, None),
        (INF, 0.78, (1.5168, 64.2)),
        (INF, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8885265B2/embodiment-2")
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
