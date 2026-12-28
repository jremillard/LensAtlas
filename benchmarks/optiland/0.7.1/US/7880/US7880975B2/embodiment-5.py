"""US7880975B2/embodiment-5: zoom lens, 13 elements, 4.93 to 127.97 mm, f/2.41 to 5.66. Optiland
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

POSITIONS = {  # focal length, F-number, half field, d5, d12, d13, d18, d21, d24
    1: (4.93, 2.41, 37.87, 0.95, 20.72, 10.36, 5.02, 6.0, 2.0),
    2: (11.57, 2.85, 18.32, 11.36, 11.0, 6.94, 8.51, 8.57, 2.1),
    3: (127.97, 5.66, 1.71, 28.96, 0.71, 1.14, 25.28, 0.54, 0.18),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-0.286945, 4.16214e-07, 2.67932e-10, -7.20494e-13, 2.60443e-15),
    6: (109.096, -9.84834e-05, 8.25521e-06, -1.31249e-07, 7.68951e-10),
    7: (0.855721, -3.42147e-04, 4.4743e-06, 2.1801e-07, -7.31836e-09),
    14: (-1.18516, 2.92303e-04, 2.55547e-06, 8.04274e-09, -1.67373e-09),
    16: (-309.369, 2.17223e-04, -1.50751e-05, 5.72254e-07, -1.43491e-09),
    19: (1.14824, 4.01887e-06, -9.3842e-07, 3.92096e-08, -4.61768e-10),
}  # fmt: skip


def rows(d5, d12, d13, d18, d21, d24):
    """Surfaces 1 to 26: radius, thickness, (index, Abbe number)."""
    return [
        (57.175, 1.7, (1.84666, 23.9)),  # 1
        (36.572, 5.75, (1.43875, 95)),
        (-478.949, 0.1, None),
        (30.0, 4.98, (1.618, 63.3)),
        (252.025, d5, None),  # 5
        (-90.229, 1.0, (2.0033, 28.3)),
        (9.357, 3.48, None),
        (-19.074, 0.9, (1.62041, 60.3)),
        (13.515, 0.0, None),
        (13.515, 1.94, (1.92286, 18.9)),  # 10
        (-131.736, 0.0, None),
        (INF, d12, None),
        (INF, d13, None),  # 13: stop
        (7.241, 3.57, (1.801, 35)),
        (209.387, 0.7, None),  # 15
        (48.547, 0.6, (2.0033, 28.3)),
        (4.621, 2.96, (1.497, 81.5)),
        (INF, d18, None),
        (22.015, 3.12, (1.83481, 42.7)),
        (-13.113, 0.5, (1.84666, 23.9)),  # 20
        (-50.136, d21, None),
        (128.008, 1.0, (1.84666, 23.9)),
        (-39.986, 0.5, (1.83481, 42.7)),
        (-761.335, d24, None),
        (INF, 0.75, (1.51633, 64.1)),  # 25
        (INF, 0.14, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7880975B2/embodiment-5")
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
    # From surface 24, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[23:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
