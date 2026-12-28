"""US12742951B2/example-2: zoom lens, 29 elements, 15.89 to 117.7 mm, f/2.72 to 3.65. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 34

POSITIONS = {  # focal length, F-number, half field, d18, d25, d28, d34
    1: (15.89, 2.72, 42.97, 1.15, 30.48, 16.7, 4.0),
    2: (44.17, 2.72, 18.52, 30.49, 1.53, 18.81, 1.5),
    3: (117.7, 3.65, 7.17, 44.98, 2.55, 0.8, 4.0),
}

ASPHERES = {  # surface: K, A3, A4, ... A16
    1: (2817960.0, -2.01854e-06, 1.0336e-06, -2.91974e-08, 2.22616e-09, -1.31926e-10, 6.64699e-12, -2.69845e-13, 8.25635e-15, -1.52534e-16, -1.29115e-19, 8.27334e-20, -1.86052e-21, 1.72123e-23, -5.67531e-26),
    8: (0.155912, -2.72967e-07, 8.28256e-07, -7.75448e-10, 1.4676e-10, -4.77605e-12, -4.25985e-13, 3.85675e-14, -1.28537e-15, 2.00524e-17, -1.27993e-19, 0.0, 0.0, 0.0, 0.0),
    19: (-16.0377, -4.38412e-07, 5.61108e-06, -3.20826e-08, -3.90328e-08, 1.34667e-08, -2.44561e-09, 2.54149e-10, -1.47919e-11, 4.4187e-13, -5.11712e-15, 0.0, 0.0, 0.0, 0.0),
    29: (-0.443728, -8.66761e-07, -2.05558e-06, 2.62283e-07, -1.13787e-07, 2.3362e-08, -2.93241e-09, 2.42673e-10, -1.28418e-11, 3.52284e-13, 1.90141e-15, -5.08578e-16, 1.73953e-17, -2.8764e-19, 2.34539e-21),
}  # fmt: skip


def rows(d18, d25, d28, d34):
    """Surfaces 1 to 50: radius, thickness, (index, Abbe number)."""
    return [
        (-80975.653, 2.8, (1.7936, 37.1)),  # 1
        (43.117, 29.77, None),
        (-82.938, 2.2, (1.64, 60.1)),
        (214.176, 0.15, None),
        (153.896, 9.02, (1.92286, 18.9)),  # 5
        (-343.598, 1.13, None),
        (198.846, 14.41, (1.497, 81.5)),
        (-92.193, 8.92, None),
        (397.557, 8.89, (1.48749, 70.2)),
        (-141.693, 2.1, (1.84666, 23.8)),  # 10
        (-182.949, 0.2, None),
        (346.662, 2.1, (1.84666, 23.8)),
        (59.135, 17.03, (1.497, 81.5)),
        (-372.774, 1.55, None),
        (241.479, 9.49, (1.43875, 94.7)),  # 15
        (-194.701, 2.0, None),
        (136.007, 12.05, (1.76385, 48.5)),
        (-157.804, d18, None),
        (111.551, 1.25, (1.95375, 32.3)),
        (24.749, 7.06, None),  # 20
        (-37.681, 0.9, (1.552, 70.7)),
        (33.995, 7.47, (1.85478, 24.8)),
        (-64.164, 4.84, None),
        (-26.795, 0.9, (1.83481, 42.7)),
        (-55.693, d25, None),  # 25
        (-37.114, 0.9, (1.603, 65.4)),
        (121.589, 1.97, (1.85478, 24.8)),
        (-4752.316, d28, None),
        (56.75, 8.97, (1.90525, 35)),
        (-125.262, 0.2, None),  # 30
        (1018.417, 1.2, (1.95375, 32.3)),
        (74.495, 5.35, (1.618, 63.3)),
        (-921.244, 3.0, None),
        (INF, d34, None),  # 34: stop
        (104.379, 1.8, (2.001, 29.1)),  # 35
        (42.34, 8.17, (1.497, 81.5)),
        (-70.551, 3.43, None),
        (127.421, 5.85, (1.51633, 64.1)),
        (-48.058, 1.1, (1.83481, 42.7)),
        (367.685, 37.96, None),  # 40
        (59.181, 8.13, (1.43875, 94.7)),
        (-46.735, 4.2, None),
        (203.248, 8.95, (1.8081, 22.8)),
        (-30.077, 1.1, (2.001, 29.1)),
        (28572.268, 0.88, None),  # 45
        (340.443, 7.42, (1.51742, 52.4)),
        (-24.606, 1.2, (1.8919, 37.1)),
        (58.804, 0.19, None),
        (36.642, 10.96, (1.48749, 70.2)),
        (-58.875, 39.46, None),  # 50
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12742951B2/example-2")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
