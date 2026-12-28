"""US8531768B2/table-1: zoom lens, 9 elements, 16.22 to 53.51 mm, f/3.6 to 5.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d6, d16, d18, d20
    1: (16.22, 3.6, 47.1, 24.748, 6.268, 7.703, 4.18333),
    2: (28.95, 5.1, 26.7, 10.693, 21.174, 6.114, 4.187381),
    3: (53.51, 5.8, 15.0, 3.022, 47.468, 1.0, 4.196534),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -6.506e-05, 2.633e-07, -6.673e-10),
    4: (0.0, -8.622e-05, 3.361e-07, -1.316e-09),
    8: (-1.654, 2.252e-05, 7.673e-08, 0.0),
    9: (0.0, 5.473e-05, -5.955e-08, 0.0),
    17: (0.0, 1.953e-05, -5.202e-08, 7.721e-11),
    18: (0.0, 3.153e-05, -1.037e-07, 1.448e-10),
}  # fmt: skip


def rows(d6, d16, d18, d20):
    """Surfaces 1 to 20: radius, thickness, (index, Abbe number)."""
    return [
        (225.037, 1.2, (1.8042, 46.5)),  # 1
        (15.089, 4.54, None),
        (35.777, 1.4, (1.54358, 55.7)),
        (25.707, 0.1, None),
        (23.83, 2.897, (1.84666, 23.8)),  # 5
        (56.89, d6, None),
        (INF, 0.2, None),  # 7: stop
        (14.282, 3.4, (1.6935, 53.2)),
        (-36.678, 0.1, None),
        (23.448, 3.4, (1.618, 63.4)),  # 10
        (-23.448, 0.8, (1.6727, 32.2)),
        (10.398, 1.732, None),
        (-65.57, 1.516, (1.72916, 54.7)),
        (-17.504, 0.867, None),
        (-113.94, 0.8, (1.6968, 55.5)),  # 15
        (20.598, d16, None),
        (104.882, 5.377, (1.54358, 55.7)),
        (-38.373, d18, None),
        (INF, 2.0, (1.5168, 64.2)),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8531768B2/table-1")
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
