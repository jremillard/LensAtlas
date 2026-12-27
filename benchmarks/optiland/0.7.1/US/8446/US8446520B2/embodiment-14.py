"""US8446520B2/embodiment-14: zoom lens, 10 elements, 5.275 to 12.378 mm, f/2.08 to 2.81. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d4, d8, d15, d17, d19
    1: (5.275, 2.07998, 45.16, 20.5042, 7.0596, 4.3377, 4.7142, 0.891824),
    2: (8.0447, 2.40399, None, 8.5076, 5.9981, 6.123, 6.0515, 0.878038),
    3: (12.378, 2.80753, None, 1.5, 3.0, 7.5808, 8.9806, 0.89669),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-2.28649, 4.25785e-04, -2.79189e-06, 2.37543e-08, -9.54904e-11, -1.07445e-15),
    5: (3.61159, -3.16565e-04, -9.25957e-06, 1.86987e-07, -1.6232e-08, -4.8045e-19),
    10: (0.0770809, -1.57049e-04, 3.10975e-06, -3.50418e-07, 1.0786e-08, 0.0),
    17: (0.0, 8.39459e-06, 8.89406e-06, -1.1845e-06, 6.69475e-08, -1.4695e-09),
}  # fmt: skip


def rows(d4, d8, d15, d17, d19):
    """Surfaces 1 to 19: radius, thickness, (index, Abbe number)."""
    return [
        (120.24, 1.7, (1.8047, 41)),  # 1
        (7.76, 4.309, None),
        (14.859, 1.8, (1.94595, 18)),
        (23.494, d4, None),
        (11.627, 1.52, (1.80359, 40.8)),  # 5
        (142.857, 0.005, (1.56732, 42.8)),
        (142.857, 0.5, (1.8061, 33.3)),
        (13.323, d8, None),
        (INF, 0.3, None),  # 9: stop
        (12.801, 3.0, (1.68863, 52.8)),  # 10
        (-36.794, 1.569, None),
        (10.372, 1.768, (1.83481, 42.7)),
        (-13.185, 0.005, (1.56732, 42.8)),
        (-13.185, 0.4, (1.7552, 27.5)),
        (6.104, d15, None),  # 15
        (18.919, 1.458, (1.60602, 57.4)),
        (-49.239, d17, None),
        (INF, 0.9, (1.5168, 64.2)),
        (INF, d19, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8446520B2/embodiment-14")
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
