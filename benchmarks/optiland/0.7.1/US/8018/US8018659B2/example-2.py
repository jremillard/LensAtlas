"""US8018659B2/example-2: zoom lens, 12 elements, 6.052 to 29.942 mm, f/3.62 to 5.99. Optiland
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

POSITIONS = {  # focal length, F-number, half field, d6, d11, d12, d17, d19
    1: (6.05208, 3.6157, 37.7, 0.75667, 8.0718, 6.03497, 2.8491, 4.19091),
    2: (13.55155, 3.7189, 14.7, 5.82465, 3.11695, 5.73281, 2.63714, 4.62924),
    3: (29.94187, 5.9893, 7.2, 7.54587, 1.2844, 1.16377, 10.406, 1.50508),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (-0.041, 9.1093e-05, -8.5914e-07, 4.4127e-09),
    5: (-0.0773, -9.7118e-05, 2.4199e-07, -4.5197e-09),
    8: (-0.8913, -2.9868e-04, 4.4157e-05, -1.4936e-06),
    13: (-0.5894, -1.9802e-04, 1.2496e-05, -1.4038e-06),
    14: (-0.7744, 8.1519e-04, -1.5789e-05, -8.8242e-07),
    18: (-1.0392, -1.5744e-04, 2.3284e-05, -9.2861e-07),
}  # fmt: skip


def rows(d6, d11, d12, d17, d19):
    """Surfaces 1 to 24: radius, thickness, (index, Abbe number)."""
    return [
        (-22.3238, 9.8, (2.14352, 17.77)),  # 1
        (INF, 0.2, None),
        (34.3707, 1.8, (1.7432, 49.34)),
        (-27.66, 0.15, None),
        (16.2455, 1.8, (1.8061, 40.92)),  # 5
        (443.7227, d6, None),
        (-36.4769, 0.5, (1.83481, 42.71)),
        (8.8033, 1.1, None),
        (-13.3508, 0.5, (1.7432, 49.34)),
        (9.6375, 1.5, (1.94595, 17.98)),  # 10
        (218.5437, d11, None),
        (INF, d12, None),  # 12: stop
        (5.4139, 2.5, (1.83481, 42.71)),
        (-13.444, 0.15, None),
        (13.3578, 1.6, (1.6968, 55.53)),  # 15
        (-9.4078, 0.5, (2.00069, 25.46)),
        (3.7083, d17, None),
        (20.2513, 1.6, (1.5254, 56.25)),
        (-35.3212, d19, None),
        (55.8049, 0.6, (2.00069, 25.46)),  # 20
        (14.7895, 2.0, (1.51633, 64.14)),
        (-10.2755, 0.6, None),
        (INF, 0.8, (1.51633, 64.14)),
        (INF, 0.5012, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8018659B2/example-2")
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
