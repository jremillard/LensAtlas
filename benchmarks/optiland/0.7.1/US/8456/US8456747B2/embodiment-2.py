"""US8456747B2/embodiment-2: zoom lens, 23 elements, 8 to 136 mm, f/1.9 to 2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 24

POSITIONS = {  # focal length, F-number, half field, d11, d16, d20, d23
    1: (8.0, 1.9, 34.51, 1.5, 0.66, 43.09, 5.55),
    2: (16.24, 1.9, 18.71, 19.17, 1.44, 22.36, 7.82),
    3: (32.98, 1.9, 9.47, 31.33, 0.65, 9.22, 9.61),
    4: (56.07, 1.9, 5.6, 37.41, 0.66, 3.93, 8.8),
    5: (136.0, 2.5, 2.32, 43.48, 0.66, 5.56, 1.1),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (253.619, 1.18483e-05, -1.376e-08, -3.90531e-11, -1.97015e-13),
}  # fmt: skip


def rows(d11, d16, d20, d23):
    """Surfaces 1 to 44: radius, thickness, (index, Abbe number)."""
    return [
        (-164.056, 2.2, (1.801, 35)),  # 1
        (131.705, 4.04, None),
        (189.822, 2.2, (1.84666, 23.8)),
        (90.749, 11.33, (1.43875, 95)),
        (-202.86, 0.5, None),  # 5
        (155.89, 9.78, (1.43387, 95.1)),
        (-123.905, 5.11, None),
        (101.141, 9.94, (1.72916, 54.7)),
        (-342.096, 0.15, None),
        (56.047, 5.55, (1.788, 47.4)),  # 10
        (103.504, d11, None),
        (231.76, 1.0, (1.83481, 42.7)),
        (13.826, 5.12, None),
        (-59.648, 5.03, (1.80809, 22.8)),
        (-13.341, 0.75, (1.83481, 42.7)),  # 15
        (36.812, d16, None),
        (24.201, 5.76, (1.60342, 38)),
        (-21.031, 1.0, None),
        (-17.399, 0.75, (1.83481, 42.7)),
        (-52.047, d20, None),  # 20
        (-24.514, 0.75, (1.755, 52.3)),
        (45.059, 2.75, (1.84666, 23.8)),
        (-378.512, d23, None),
        (INF, 1.34, None),  # 24: stop
        (846.116, 4.51, (1.67003, 47.2)),  # 25
        (-32.916, 0.2, None),
        (51.557, 3.71, (1.48749, 70.2)),
        (-664.151, 0.15, None),
        (90.425, 5.79, (1.50127, 56.5)),
        (-32.267, 1.2, (1.883, 40.8)),  # 30
        (-471.83, 33.0, None),
        (64.432, 5.22, (1.497, 81.5)),
        (-43.149, 0.5, None),
        (-138.707, 1.4, (1.834, 37.2)),
        (27.24, 5.2, (1.48749, 70.2)),  # 35
        (-366.027, 2.12, None),
        (50.056, 7.49, (1.50127, 56.5)),
        (-25.415, 1.4, (1.883, 40.8)),
        (-120.075, 1.32, None),
        (48.467, 4.97, (1.51742, 52.4)),  # 40
        (-69.886, 4.0, None),
        (INF, 33.0, (1.60859, 46.4)),
        (INF, 13.2, (1.51633, 64.2)),
        (INF, 7.95, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8456747B2/embodiment-2")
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
