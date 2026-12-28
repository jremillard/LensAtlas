"""US12517333B2/example-5: zoom lens, 9 elements, 20.61 to 48.5 mm, f/4.63 to 6.49. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d6, d13, d15, d18, d20
    1: (20.61, 4.63, 41.17, 41.21, 4.86, 6.56, 9.48, 10.49),
    2: (33.7, 5.88, 30.56, 15.16, 6.13, 8.2, 6.58, 20.91),
    3: (48.5, 6.49, 23.03, 1.01, 7.4, 6.82, 6.69, 31.34),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 8.19088e-06, -4.23962e-08, 4.87158e-11, 2.634e-13, -6.28278e-16),
    4: (-179.037, 6.17666e-06, -5.09905e-08, 3.25197e-11, 3.67841e-13, -9.82139e-16),
    19: (0.0, -1.33629e-04, 9.73781e-08, 1.70352e-09, -1.81236e-11, 4.8154e-14),
    20: (0.0, -1.31273e-04, 3.10386e-07, 7.12932e-12, -5.06314e-12, 1.39234e-14),
}  # fmt: skip


def rows(d6, d13, d15, d18, d20):
    """Surfaces 1 to 20: radius, thickness, (index, Abbe number)."""
    return [
        (80.208, 1.4, (1.63854, 55.4)),  # 1
        (19.361, 14.61, None),
        (-164.348, 2.8, (1.5311, 55.9)),
        (253.136, 0.15, None),
        (38.801, 2.51, (1.92286, 20.9)),  # 5
        (55.307, d6, None),
        (21.105, 4.44, (1.91082, 35.3)),
        (-157.113, 0.1, None),
        (-95.832, 4.01, (1.85451, 25.2)),
        (15.464, 0.27, None),  # 10
        (20.249, 2.55, (1.6393, 44.9)),
        (-54.619, 1.98, None),
        (INF, d13, None),  # 13: stop
        (-20.018, 0.8, (1.83481, 42.7)),
        (-24.304, d15, None),  # 15
        (INF, 5.38, None),
        (-79.509, 2.82, (1.497, 81.5)),
        (-23.407, d18, None),
        (106.844, 3.57, (1.5311, 55.9)),
        (35.485, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12517333B2/example-5")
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
