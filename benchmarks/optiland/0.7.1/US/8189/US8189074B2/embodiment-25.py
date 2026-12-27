"""US8189074B2/embodiment-25: zoom lens, 12 elements, 14.371 to 43.12 mm, f/3.6 to 5.75. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13  # not given in the patent

POSITIONS = {  # focal length, F-number, half field, d6, d8, d13, d17, d21
    1: (14.3706, 3.6007, 40.7813, 23.2602, 2.46, 2.8, 10.5352, 14.962468),
    2: (25.6936, 4.7006, None, 8.4145, 3.1905, 10.0335, 7.3384, 19.187244),
    3: (43.1199, 5.75075, None, 1.5391, 2.7596, 22.2951, 2.0, 23.425613),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, 4.90501e-05, 1.81313e-07, 1.44948e-09, -4.67024e-12),
    8: (0.0, 1.18002e-04, 5.03323e-07, 5.73806e-09, 3.80432e-11),
    19: (0.0, 1.82411e-05, 2.50638e-07, -6.17574e-09, 3.94938e-11),
}  # fmt: skip


def rows(d6, d8, d13, d17, d21):
    """Surfaces 1 to 21: radius, thickness, (index, Abbe number)."""
    return [
        (30.7758, 1.1, (1.82072, 44.3)),  # 1
        (12.9798, 5.9667, None),
        (-98.1644, 0.8, (1.8042, 46.5)),
        (26.0857, 0.15, None),
        (19.7217, 2.4473, (1.94595, 18)),  # 5
        (45.826, d6, None),
        (14.3768, 4.5, (1.805, 40.9)),
        (16.928, d8, None),
        (16.8037, 0.7, (1.92817, 21.8)),
        (9.2592, 0.01, (1.56732, 42.8)),  # 10
        (9.2592, 2.7438, (1.72918, 54.7)),
        (-65.9758, 0.6619, None),
        (INF, d13, None),  # 13: stop
        (-43.9873, 0.6, (1.77203, 33.3)),
        (13.5821, 0.01, (1.56732, 42.8)),  # 15
        (13.5821, 1.9452, (1.84666, 23.8)),
        (42.6465, d17, None),
        (24.6556, 4.2209, (1.67212, 53.5)),
        (-16.8342, 2.3962, None),
        (-12.9218, 0.8, (1.75772, 51.1)),  # 20
        (-59.7117, d21, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8189074B2/embodiment-25")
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
