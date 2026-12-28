"""US7301711B2/table-9: zoom lens, 16 elements, 16.48 to 48.5 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, d5, d15, d22, d29
    1: (16.48, 2.9, 3.1, 18.95, 5.67, 39.005966),
    2: (28.0, 2.9, 18.08, 8.14, 3.36, 51.1116),
    3: (48.5, 2.9, 36.61, 1.5, 2.0, 65.4806),
}

ASPHERES = {  # surface: K, A4, A6, A8
    6: (0.0, 1.7237e-05, -3.5923e-08, 8.6357e-11),
    20: (0.0, -8.752e-06, -2.7625e-08, 0.0),
    28: (0.0, -1.9706e-05, -1.497e-08, 9.9911e-11),
    29: (0.0, 1.2475e-06, 8.1231e-09, 1.3513e-10),
}  # fmt: skip


def rows(d5, d15, d22, d29):
    """Surfaces 1 to 29: radius, thickness, (index, Abbe number)."""
    return [
        (252.376, 2.4, (1.84666, 23.8)),  # 1
        (96.113, 6.24, (1.713, 53.9)),
        (1178.869, 0.2, None),
        (64.274, 4.92, (1.7725, 49.6)),
        (128.561, d5, None),  # 5
        (57.405, 0.1, (1.52972, 42.7)),
        (44.29, 1.45, (1.83481, 42.7)),
        (13.425, 6.6, None),
        (-50.307, 1.2, (1.83481, 42.7)),
        (38.535, 0.4, None),  # 10
        (27.886, 6.33, (1.64769, 33.8)),
        (-40.569, 1.15, None),
        (-22.568, 1.2, (1.804, 46.6)),
        (52.59, 3.43, (1.84666, 23.8)),
        (-52.59, d15, None),  # 15
        (INF, 2.4, None),  # 16: stop
        (53.231, 3.86, (1.497, 81.6)),
        (-109.498, 0.81, None),
        (33.281, 6.59, (1.58636, 60.9)),
        (-70.753, 4.37, None),  # 20
        (-22.486, 1.25, (1.834, 37.2)),
        (2576.841, d22, None),
        (37.054, 7.71, (1.497, 81.6)),
        (-37.054, 0.2, None),
        (30214.658, 1.2, (1.80518, 25.4)),  # 25
        (66.294, 4.5, (1.48749, 70.2)),
        (-66.294, 0.3, None),
        (-500.0, 3.73, (1.58636, 60.9)),
        (-69.895, d29, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7301711B2/table-9")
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
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
print(json.dumps(out))
