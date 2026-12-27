"""US8004585B2/embodiment-14: zoom lens, 19 elements, 12.361 to 58.206 mm, f/3.59 to 5.65. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 17  # not given in the patent

POSITIONS = {  # focal length, F-number, half field, d6, d14, d16, d23, d31
    1: (12.3606, 3.59003, 44.6462, 0.4179, 14.8605, 2.9824, 6.851, 14.968672),
    2: (26.8091, 4.95559, None, 12.1408, 6.0603, 3.9321, 3.1106, 27.744334),
    3: (58.2061, 5.65473, None, 25.2691, 1.3629, 4.3321, 2.0, 41.075348),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    13: (5.57201, -3.5637e-05, -3.74234e-07, -1.39332e-08, 3.28664e-10, -4.83633e-12),
    15: (0.0, 1.15577e-05, -5.20999e-07, 1.1976e-07, 1.70358e-10, 0.0),
    16: (0.0, 4.94436e-05, -4.81411e-07, 1.04384e-07, 6.85884e-10, 0.0),
    24: (0.0, 8.79077e-06, -1.74664e-06, 4.96314e-08, -8.19694e-10, 2.72586e-12),
    25: (2.19312, 6.16469e-05, -8.57834e-07, 2.53752e-08, -3.86943e-10, 0.0),
}  # fmt: skip


def rows(d6, d14, d16, d23, d31):
    """Surfaces 1 to 31: radius, thickness, (index, Abbe number)."""
    return [
        (80.0, 1.2, (1.84666, 23.8)),  # 1
        (43.6747, 0.01, (1.56732, 42.8)),
        (43.6747, 4.4158, (1.62299, 58.1)),
        (314.9689, 0.15, None),
        (39.8594, 3.9998, (1.58913, 61.3)),  # 5
        (199.87, d6, None),
        (107.6653, 0.7, (1.883, 40.8)),
        (8.9187, 4.7787, None),
        (-28.6746, 0.6, (1.72916, 54.7)),
        (18.5587, 0.01, (1.56732, 42.8)),  # 10
        (18.5587, 1.385, (1.94595, 18)),
        (44.7372, 0.15, None),
        (22.5031, 1.8309, (1.684, 31.3)),
        (149.3133, d14, None),
        (31.6323, 1.9149, (1.60671, 57.4)),  # 15
        (-23.4076, d16, None),
        (INF, 0.8, None),  # 17: stop
        (10.4268, 3.7059, (1.49434, 66.2)),
        (293.3333, 0.01, (1.56732, 42.8)),
        (293.3333, 0.6, (1.82093, 33.5)),  # 20
        (12.2448, 2.8685, None),
        (-60.3477, 0.7, (1.8042, 46.5)),
        (INF, d23, None),
        (23.634, 3.8902, (1.606, 57.5)),
        (-22.4583, 0.15, None),  # 25
        (27.7233, 3.9919, (1.48749, 70.4)),
        (-21.0461, 0.01, (1.56732, 42.8)),
        (-21.0461, 0.7, (1.82852, 29.8)),
        (18.799, 3.5351, None),
        (29.9451, 2.5313, (1.84666, 23.8)),  # 30
        (-705.1699, d31, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8004585B2/embodiment-14")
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
