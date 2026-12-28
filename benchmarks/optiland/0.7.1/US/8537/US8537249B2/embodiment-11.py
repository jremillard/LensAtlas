"""US8537249B2/embodiment-11: zoom lens, 14 elements, 46.35 to 169.751 mm, f/4.12 to 5.77. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d5, d10, d19, d21, d23, d25
    1: (46.3497, 4.12039, 13.2846, 1.314, 26.9275, 2.8399, 22.5378, 2.0899, 15.049679),
    2: (88.7127, 4.94435, 6.8431, 15.0273, 13.2142, 6.5131, 15.8042, 5.1503, 15.04921),
    3: (169.7506, 5.7688, 3.5702, 27.2023, 1.0393, 2.6, 16.1489, 8.7188, 15.047798),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, -1.65606e-05, 2.96094e-09, -5.51539e-10, -1.23508e-11),
    12: (0.0, 3.95684e-06, 1.17275e-07, -3.1082e-09, 3.06075e-12),
    17: (0.0, -2.21444e-05, 1.3606e-07, -4.73887e-09, 4.21207e-11),
}  # fmt: skip


def rows(d5, d10, d19, d21, d23, d25):
    """Surfaces 1 to 25: radius, thickness, (index, Abbe number)."""
    return [
        (53.224, 4.1625, (1.48749, 70.4)),  # 1
        (-320.5703, 0.15, None),
        (36.8024, 1.0, (1.85026, 32.3)),
        (24.5963, 5.0, (1.497, 81.6)),
        (113.6485, d5, None),  # 5
        (204.9789, 0.8, (1.8061, 33.3)),
        (13.0819, 2.5308, (1.94595, 18)),
        (24.3672, 1.8068, None),
        (-39.5675, 0.7, (1.8042, 46.5)),
        (91.0487, d10, None),  # 10
        (17.8147, 4.8376, (1.73077, 40.5)),
        (-238.6934, 1.5735, None),
        (INF, 1.5, None),  # 13: stop
        (53.3719, 0.8, (1.90366, 31.3)),
        (12.3654, 3.6759, (1.48749, 70.4)),  # 15
        (39.6483, 1.6, None),
        (21.9977, 4.876, (1.58913, 61.3)),
        (-21.4614, 0.7, (1.76182, 26.6)),
        (-34.4576, d19, None),
        (38.4534, 0.7, (1.7725, 49.6)),  # 20
        (15.2648, d21, None),
        (-24.2069, 0.8, (1.8042, 46.5)),
        (137.2031, d23, None),
        (54.8189, 4.0266, (1.84666, 23.8)),
        (-50.7394, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8537249B2/embodiment-11")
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
