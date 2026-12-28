"""US12742951B2/example-5: zoom lens, 31 elements, 17.66 to 134.64 mm, f/3 to 4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 38

POSITIONS = {  # focal length, F-number, half field, d22, d29, d32, d37
    1: (17.66, 3.0, 39.97, 1.5, 13.22, 29.61, 16.19),
    2: (44.74, 3.0, 18.3, 24.26, 3.96, 24.52, 7.78),
    3: (134.64, 4.0, 6.27, 35.51, 7.16, 0.8, 17.05),
}

ASPHERES = {  # surface: K, A3, A4, ... A16
    1: (-34.4971, -6.21894e-07, 8.5355e-07, -4.74839e-08, 3.82655e-09, -1.80525e-10, 6.63229e-12, -2.49357e-13, 8.2436e-15, -1.51402e-16, -5.16527e-19, 8.9621e-20, -1.85266e-21, 1.63703e-23, -5.25439e-26),
    10: (-2.95095, 2.67717e-07, 4.277e-07, -1.10611e-09, 1.45247e-10, -9.81919e-12, 2.25802e-13, 8.96999e-15, -6.22602e-16, 1.22692e-17, -8.41239e-20, 0.0, 0.0, 0.0, 0.0),
    23: (-86.4316, 5.32901e-06, 6.46097e-06, 1.32916e-07, -8.40957e-08, 2.12859e-08, -3.02313e-09, 2.51982e-10, -1.27004e-11, 3.68446e-13, -4.7591e-15, 0.0, 0.0, 0.0, 0.0),
    33: (-0.0128543, -2.59081e-07, -2.42156e-06, 3.24367e-07, -1.11378e-07, 2.22569e-08, -2.84388e-09, 2.40461e-10, -1.29849e-11, 3.74538e-13, 6.47086e-17, -4.31951e-16, 1.78237e-17, -4.31461e-19, 5.62346e-21),
}  # fmt: skip


def rows(d22, d29, d32, d37):
    """Surfaces 1 to 54: radius, thickness, (index, Abbe number)."""
    return [
        (293.374, 2.8, (1.801, 35)),  # 1
        (43.844, 19.49, None),
        (722.817, 2.2, (1.801, 35)),
        (186.698, 12.23, None),
        (-85.899, 2.2, (1.63854, 55.4)),  # 5
        (614.885, 0.15, None),
        (198.065, 7.53, (1.95906, 17.5)),
        (-366.904, 2.53, None),
        (160.257, 16.32, (1.52841, 76.5)),
        (-104.808, 10.02, None),  # 10
        (193.188, 11.88, (1.497, 81.5)),
        (-163.662, 2.1, (1.8081, 22.8)),
        (-278.157, 0.2, None),
        (177.253, 2.1, (1.80518, 25.4)),
        (57.914, 16.89, (1.43875, 94.7)),  # 15
        (-311.191, 0.66, None),
        (208.858, 6.0, (1.43387, 95.1)),
        (-526.675, 0.48, None),
        (185.542, 5.18, (1.43387, 95.1)),
        (-919.505, 0.64, None),  # 20
        (119.886, 8.67, (1.76385, 48.5)),
        (-297.546, d22, None),
        (155.145, 1.25, (2.0033, 28.3)),
        (22.448, 7.04, None),
        (-65.034, 0.9, (1.52841, 76.5)),  # 25
        (26.504, 9.62, (1.7888, 28.4)),
        (-40.069, 1.47, None),
        (-29.752, 0.9, (1.7725, 49.6)),
        (-178.79, d29, None),
        (-25.906, 0.9, (1.603, 65.4)),  # 30
        (53.733, 2.53, (1.85478, 24.8)),
        (1560.803, d32, None),
        (51.701, 6.74, (1.90525, 35)),
        (-173.045, 0.2, None),
        (208.217, 1.2, (1.95375, 32.3)),  # 35
        (35.26, 6.83, (1.618, 63.3)),
        (336.533, d37, None),
        (INF, 1.8, None),  # 38: stop
        (82.389, 1.8, (1.95375, 32.3)),
        (56.298, 7.35, (1.497, 81.5)),  # 40
        (-105.447, 7.77, None),
        (98.328, 7.54, (1.51633, 64.1)),
        (-42.277, 2.0, (1.8515, 40.8)),
        (123.007, 20.94, None),
        (60.046, 8.83, (1.43875, 94.7)),  # 45
        (-42.904, 4.2, None),
        (100.749, 9.16, (1.8081, 22.8)),
        (-27.659, 1.1, (2.001, 29.1)),
        (118.913, 1.0, None),
        (81.793, 9.51, (1.51742, 52.4)),  # 50
        (-27.532, 1.2, (1.90525, 35)),
        (61.505, 0.28, None),
        (39.628, 9.55, (1.51633, 64.1)),
        (-58.875, 44.14, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12742951B2/example-5")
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
