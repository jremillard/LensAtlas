"""US9459433B2/example-2: zoom lens, 17 elements, 40.81 to 147 mm, f/2.87 to 2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d5, d12, d20, d23, d25
    1: (40.81, 2.87, 15.19, 2.0, 59.2666, 2.5, 14.8029, 2.99285),
    2: (77.27, 2.88, None, 32.85155, 28.41505, 4.17182, 12.98376, 3.14018),
    3: (147.0, 2.88, None, 59.48055, 1.78605, 3.17256, 14.13682, 2.9864),
}

ASPHERES = {  # surface: K, A4, A6, A8
    14: (0.0, -1.2015e-06, 1.3512e-08, 5.8359e-12),
    15: (0.0, 2.0862e-05, 2.9914e-09, 1.7848e-11),
    19: (0.0, 7.8102e-06, -3.7124e-08, -2.8476e-11),
    20: (0.0, 4.2836e-06, -3.2041e-08, -1.2079e-11),
    23: (-0.7549, 6.2561e-06, 5.7318e-09, 0.0),
}  # fmt: skip


def rows(d5, d12, d20, d23, d25):
    """Surfaces 1 to 32: radius, thickness, (index, Abbe number)."""
    return [
        (153.9342, 2.6, (1.7552, 27.51)),  # 1
        (89.4468, 8.14, (1.53775, 74.69)),
        (-452.3801, 0.15, None),
        (105.1859, 5.38, (1.43875, 94.93)),
        (537.9832, d5, None),  # 5
        (-4251.3406, 3.43, (1.84666, 23.78)),
        (-100.3661, 0.15, None),
        (-241.8921, 1.6, (1.48749, 70.23)),
        (31.6758, 2.74, (1.84666, 23.78)),
        (37.29, 5.72, None),  # 10
        (-43.0873, 1.5, (1.83481, 42.71)),
        (1933.9919, d12, None),
        (INF, 1.5, None),  # 13: stop
        (30.8214, 6.05, (1.497, 81.54)),
        (-84.2156, 4.98, None),  # 15
        (74.7979, 1.5, (1.8, 29.84)),
        (26.8987, 6.79, (1.53775, 74.69)),
        (-48.7068, 0.15, None),
        (1439.8277, 2.96, (1.58313, 59.38)),
        (-57.567, d20, None),  # 20
        (388.4895, 1.72, (1.92286, 18.9)),
        (-105.4464, 1.1, (1.7432, 49.29)),
        (20.6986, d23, None),
        (-65.14, 1.2, (1.61293, 37)),
        (30.391, d25, None),  # 25
        (39.2635, 3.25, (1.83481, 42.71)),
        (-368.4753, 0.15, None),
        (59.0291, 1.6, (1.78472, 25.68)),
        (42.3668, 2.76, (1.83481, 42.71)),
        (300.0, 24.7617, None),  # 30
        (INF, 4.0, (1.51633, 64.14)),
        (INF, 0.8, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9459433B2/example-2")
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
    # From surface 30, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[29:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
