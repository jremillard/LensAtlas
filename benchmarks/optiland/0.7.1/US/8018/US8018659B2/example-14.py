"""US8018659B2/example-14: zoom lens, 13 elements, 6.072 to 29.955 mm, f/3.39 to 5.9. Optiland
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

POSITIONS = {  # focal length, F-number, half field, d7, d12, d13, d18, d20
    1: (6.07178, 3.3875, 37.7, 0.69477, 8.26624, 7.25378, 2.21643, 4.07132),
    2: (13.52809, 4.0537, 15.5, 5.06088, 3.90348, 5.35083, 3.17585, 5.06226),
    3: (29.95461, 5.9, 7.4, 7.57328, 1.38895, 1.19238, 10.84933, 1.49915),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.0366, 2.31e-04, -2.3544e-06, 2.5544e-08, -1.1763e-10),
    3: (-0.03, -2.7534e-04, 3.1374e-06, -8.4181e-09, 0.0),
    4: (0.0011, -4.5516e-04, 9.802e-06, -8.5631e-09, 0.0),
    14: (-0.5838, -1.231e-04, -1.3763e-06, 2.1745e-07, 0.0),
    15: (-0.7838, 5.7429e-04, -1.3882e-05, 4.2336e-07, 0.0),
    19: (-1.0645, 5.9099e-04, -1.7414e-05, 3.6786e-07, 0.0),
}  # fmt: skip


def rows(d7, d12, d13, d18, d20):
    """Surfaces 1 to 25: radius, thickness, (index, Abbe number)."""
    return [
        (-17.1748, 10.3, (2.14352, 17.77)),  # 1
        (INF, 0.2, None),
        (16.7286, 2.3, (1.8061, 40.92)),
        (-53.668, 0.1, (1.63494, 23.22)),
        (3204.9577, 0.15, None),  # 5
        (14.7128, 1.6, (1.90366, 31.32)),
        (82.2131, d7, None),
        (-19840.0, 0.5, (1.83481, 42.71)),
        (11.0784, 1.6, None),
        (-9.121, 0.5, (1.72916, 54.68)),  # 10
        (13.2632, 1.2, (1.94595, 17.98)),
        (281.7281, d12, None),
        (INF, d13, None),  # 13: stop
        (5.7953, 2.5, (1.83481, 42.71)),
        (-18.0769, 0.15, None),  # 15
        (11.1053, 1.7, (1.6968, 55.53)),
        (-16.671, 0.5, (2.00069, 25.46)),
        (3.7744, d18, None),
        (9.8539, 1.6, (1.5254, 56.25)),
        (37.3912, d20, None),  # 20
        (16.0798, 0.6, (2.0033, 28.27)),
        (5.636, 3.0, (1.51633, 64.14)),
        (-10.5926, 0.6, None),
        (INF, 0.8, (1.51633, 64.14)),
        (INF, 0.5016, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8018659B2/example-14")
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
