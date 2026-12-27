"""US8339501B2/embodiment-3: zoom lens, 18 elements, 4.635 to 131.986 mm, f/2.91 to 5.74. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 17

POSITIONS = {  # focal length, F-number, half field, d8, d16, d17, d26, d30, d32
    1: (4.6352, 2.91051, 42.227, 0.4634, 32.7163, 3.0, 8.3736, 8.5621, 0.895479),
    2: (24.719, 3.83626, None, 27.2351, 7.0706, 1.9555, 13.4977, 18.9262, 0.909821),
    3: (131.9861, 5.7437, None, 46.0997, 2.0016, 0.0, 37.6116, 7.477, 0.913062),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    9: (-1580270.0, 2.32838e-04, -4.96964e-06, 7.39225e-08, -7.11133e-10, 2.94909e-12, 1.76121e-15, -2.81543e-17),
    10: (-0.00550006, 2.23488e-04, -1.14647e-07, -1.47148e-07, 7.89097e-09, -1.45562e-10, 1.95815e-13, -4.69388e-17),
    19: (0.0, -7.27236e-05, -7.85554e-08, 1.0547e-08, 1.71459e-10, -2.50985e-11, 0.0, 0.0),
}  # fmt: skip


def rows(d8, d16, d17, d26, d30, d32):
    """Surfaces 1 to 32: radius, thickness, (index, Abbe number)."""
    return [
        (113.045, 1.25, (1.84666, 23.8)),  # 1
        (58.964, 0.01, (1.56732, 42.8)),
        (58.964, 3.017, (1.48749, 70.4)),
        (365.268, 0.15, None),
        (70.63, 2.855, (1.497, 81.6)),  # 5
        (-1906.808, 0.15, None),
        (40.294, 2.418, (1.60311, 60.7)),
        (86.003, d8, None),
        (7105.29, 1.2, (1.8047, 41)),
        (7.622, 4.766, None),  # 10
        (-21.52, 0.7, (1.8042, 46.5)),
        (23.998, 0.01, (1.56732, 42.8)),
        (23.998, 1.239, (1.94595, 18)),
        (69.277, 0.15, None),
        (20.267, 1.423, (1.92286, 20.9)),  # 15
        (84.531, d16, None),
        (INF, d17, None),  # 17: stop
        (INF, 1.2, None),
        (14.492, 1.689, (1.58332, 59.1)),
        (-56.292, 4.115, None),  # 20
        (21.104, 1.468, (1.60311, 60.7)),
        (-29.322, 0.01, (1.56732, 42.8)),
        (-29.322, 0.7, (1.8061, 33.3)),
        (14.101, 0.717, None),
        (208.735, 1.385, (1.497, 81.6)),  # 25
        (-16.426, d26, None),
        (22.387, 1.914, (1.60311, 60.7)),
        (-40.007, 0.01, (1.56732, 42.8)),
        (-40.007, 0.6, (1.71736, 29.5)),
        (-1568.875, d30, None),  # 30
        (INF, 0.9, (1.5168, 64.2)),
        (INF, d32, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8339501B2/embodiment-3")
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
