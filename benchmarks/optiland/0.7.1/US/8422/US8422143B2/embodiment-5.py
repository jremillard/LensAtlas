"""US8422143B2/embodiment-5: zoom lens, 14 elements, 12.33 to 23.91 mm, f/3.6 to 4.6. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d8, d10, d15, d21, d28
    1: (12.33, 3.6, 50.6, 12.24, 21.01, 2.2, 7.7, 37.907806),
    2: (16.04, 3.9, 42.1, 5.46, 15.24, 4.04, 7.39, 42.158669),
    3: (23.91, 4.6, 30.5, 3.88, 4.0, 8.9, 5.6, 50.341619),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -2.179e-05, 2.04e-08, -2.875e-11, -3.088e-15),
    6: (0.0, 1.127e-05, -1.572e-07, 5.429e-10, -1.22e-12),
    23: (0.0, 1.423e-05, 5.497e-08, -3.793e-10, 0.0),
}  # fmt: skip


def rows(d8, d10, d15, d21, d28):
    """Surfaces 1 to 28: radius, thickness, (index, Abbe number)."""
    return [
        (54.577, 1.5, (1.805, 34.9)),  # 1
        (25.604, 2.0, None),
        (36.01, 1.5, (1.805, 46.7)),
        (18.205, 11.41, None),
        (402.624, 1.8, (1.6461, 57.2)),  # 5
        (25.534, 3.92, None),
        (39.824, 3.0, (1.84697, 23.9)),
        (123.764, d8, None),
        (INF, 2.0, (1.51633, 64.1)),
        (INF, d10, None),  # 10
        (44.796, 2.72, (1.55374, 43.8)),
        (331.611, 0.1, None),
        (27.991, 3.64, (1.48749, 70.2)),
        (-19.756, 1.0, (1.80518, 25.4)),
        (-33.364, d15, None),  # 15
        (INF, 1.5, None),  # 16: stop
        (-33.026, 2.4, (1.77194, 26.4)),
        (-10.635, 1.0, (1.7725, 48.5)),
        (26.496, 0.0, None),
        (23.806, 1.9, (1.62489, 35.5)),  # 20
        (167.952, d21, None),
        (161.568, 4.22, (1.56907, 71.3)),
        (-15.157, 0.1, None),
        (-21.56, 4.48, (1.48749, 70.2)),
        (-11.516, 1.0, (1.80518, 25.4)),  # 25
        (-37.857, 0.1, None),
        (-635.386, 3.14, (1.57552, 43)),
        (-30.202, d28, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8422143B2/embodiment-5")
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
