"""US8537249B2/embodiment-4: zoom lens, 14 elements, 41.2 to 169.75 mm, f/4.12 to 5.77. Optiland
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
    1: (41.2001, 4.12045, 15.0729, 1.2796, 29.1073, 2.6029, 22.7865, 1.5, 15.050375),
    2: (83.6369, 4.9446, None, 16.2394, 14.1475, 6.5552, 16.2852, 4.049, 15.049989),
    3: (169.75, 5.76841, None, 29.2429, 1.144, 2.5686, 15.6044, 8.7164, 15.047189),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, -1.42197e-05, -3.87023e-08, -7.25139e-10, -1.69659e-11),
    12: (0.0, 5.33503e-06, 5.614e-08, -3.64586e-09, 3.30029e-12),
    17: (0.0, -2.5457e-05, 1.62685e-07, -6.47257e-09, 6.23772e-11),
}  # fmt: skip


def rows(d5, d10, d19, d21, d23, d25):
    """Surfaces 1 to 25: radius, thickness, (index, Abbe number)."""
    return [
        (52.4491, 4.1649, (1.48749, 70.4)),  # 1
        (-406.3817, 0.15, None),
        (38.2011, 1.0, (1.85026, 32.3)),
        (25.1895, 5.0, (1.497, 81.6)),
        (129.0381, d5, None),  # 5
        (3113.9546, 0.8, (1.8061, 33.3)),
        (13.0945, 2.7565, (1.94595, 18)),
        (25.7173, 1.8289, None),
        (-42.7327, 0.7, (1.8042, 46.5)),
        (86.2371, d10, None),  # 10
        (17.8562, 4.4736, (1.73077, 40.5)),
        (-555.9357, 1.5, None),
        (INF, 1.8095, None),  # 13: stop
        (47.1043, 0.8, (1.90366, 31.3)),
        (12.3033, 3.2584, (1.48749, 70.4)),  # 15
        (33.0188, 1.6, None),
        (21.1658, 4.772, (1.58913, 61.3)),
        (-20.484, 0.7, (1.76182, 26.6)),
        (-32.122, d19, None),
        (41.5305, 0.7, (1.7725, 49.6)),  # 20
        (15.9407, d21, None),
        (-25.7566, 0.8, (1.8042, 46.5)),
        (155.4282, d23, None),
        (48.685, 3.8586, (1.84666, 23.8)),
        (-62.8994, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8537249B2/embodiment-4")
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
