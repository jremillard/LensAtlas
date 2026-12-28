"""US9715091B2/embodiment-6: zoom lens, 26 elements, 9 to 1080 mm, f/1.8 to 5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 29

POSITIONS = {  # focal length, F-number, half field, d10, d17, d24, d28, d51
    1: (9.0, 1.8, 31.43, 2.67, 286.72, 1.5, 3.0, 11.977549),
    2: (90.0, 1.8, 3.5, 148.22, 107.71, 14.45, 23.51, 11.979448),
    3: (1080.0, 5.6, 0.29, 194.19, 1.98, 13.5, 84.22, 12.029532),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (-4155620.0, 1.19348e-06, -1.02612e-10, 3.61444e-13),
    19: (-5.14987, -1.42395e-07, 3.56009e-11, -2.80215e-15),
    25: (2.56737, -8.50439e-08, -3.35634e-11, 1.62886e-15),
}  # fmt: skip


def rows(d10, d17, d24, d28, d51):
    """Surfaces 1 to 51: radius, thickness, (index, Abbe number)."""
    return [
        (18038.086, 6.0, (1.834, 37.2)),  # 1
        (342.554, 2.21, None),
        (347.445, 27.44, (1.43387, 95.1)),
        (-499.176, 26.19, None),
        (325.077, 17.73, (1.43387, 95.1)),  # 5
        (5634.881, 0.25, None),
        (258.904, 20.76, (1.43387, 95.1)),
        (4202.299, 1.2, None),
        (210.198, 14.0, (1.497, 81.5)),
        (414.167, d10, None),  # 10
        (17543.108, 2.2, (2.0033, 28.3)),
        (92.815, 6.86, None),
        (-108.038, 1.4, (1.883, 40.8)),
        (50.682, 7.4, (1.95906, 17.5)),
        (-221.45, 3.18, None),  # 15
        (-62.429, 1.6, (1.755, 52.3)),
        (82.841, d17, None),
        (164.117, 12.68, (1.5924, 68.3)),
        (-122.176, 0.5, None),
        (121.814, 7.68, (1.59282, 68.6)),  # 20
        (606.634, 0.2, None),
        (122.771, 2.5, (1.84666, 23.8)),
        (63.969, 14.11, (1.43875, 94.9)),
        (3015.157, d24, None),
        (171.034, 3.5, (1.6668, 33)),  # 25
        (95.139, 0.21, None),
        (98.146, 9.36, (1.64, 60.1)),
        (-675.791, d28, None),
        (INF, 3.31, None),  # 29: stop
        (-81.931, 1.4, (1.816, 46.6)),  # 30
        (33.583, 0.2, None),
        (33.682, 6.02, (1.80809, 22.8)),
        (3707.619, 5.24, None),
        (-84.153, 1.4, (1.883, 40.8)),
        (555.793, 27.73, None),  # 35
        (-177.582, 1.8, (1.755, 52.3)),
        (108.778, 2.84, (1.84666, 23.8)),
        (97.497, 3.03, None),
        (1212.081, 6.79, (1.48749, 70.2)),
        (-38.48, 0.2, None),  # 40
        (-348.818, 1.6, (1.883, 40.8)),
        (48.776, 8.71, (1.497, 81.5)),
        (-53.62, 0.2, None),
        (1020.319, 8.29, (1.56732, 42.8)),
        (-31.299, 1.6, (1.883, 40.8)),  # 45
        (-85.99, 0.2, None),
        (82.479, 7.89, (1.48749, 70.2)),
        (-48.408, 14.0, None),
        (INF, 33.0, (1.60859, 46.4)),
        (INF, 13.2, (1.51633, 64.2)),  # 50
        (INF, d51, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9715091B2/embodiment-6")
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
