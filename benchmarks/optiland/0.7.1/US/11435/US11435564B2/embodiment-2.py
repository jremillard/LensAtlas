"""US11435564B2/embodiment-2: zoom lens, 28 elements, 15.58 to 130 mm, f/2.73 to 3.89. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 29

POSITIONS = {  # focal length, F-number, half field, d18, d25, d28, d31
    1: (15.58, 2.73, 43.53, 0.69, 32.55, 15.77, 24.53),
    2: (45.0, 2.73, 18.21, 41.92, 5.31, 16.0, 10.3),
    3: (130.0, 3.89, 6.5, 63.54, 7.2, 1.3, 1.5),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 5.24769e-07, 2.3538e-10, -1.85666e-13, 6.17119e-17, -8.2178e-21),
    8: (0.0, 6.10331e-07, -1.4985e-11, 4.84677e-14, -6.88074e-17, 2.18402e-20),
    19: (0.0, 2.13155e-06, -4.0685e-09, 9.20467e-12, -1.88863e-14, 1.82968e-17),
    30: (0.0, -3.98145e-06, 1.84633e-09, -1.62747e-12, 0.0, 0.0),
}  # fmt: skip


def rows(d18, d25, d28, d31):
    """Surfaces 1 to 49: radius, thickness, (index, Abbe number)."""
    return [
        (462.092, 2.58, (1.801, 35)),  # 1
        (42.361, 28.69, None),
        (-78.433, 1.65, (1.64, 60.1)),
        (333.611, 1.03, None),
        (167.127, 7.1, (1.95906, 17.5)),  # 5
        (-456.682, 1.5, None),
        (220.656, 11.18, (1.53775, 74.7)),
        (-98.247, 5.37, None),
        (-1260.553, 9.06, (1.48749, 70.2)),
        (-81.355, 2.0, (1.85025, 30.1)),  # 10
        (-134.002, 0.2, None),
        (169.188, 1.84, (1.84666, 23.8)),
        (60.553, 15.34, (1.43875, 94.7)),
        (-231.208, 0.18, None),
        (144.052, 7.41, (1.53775, 74.7)),  # 15
        (-472.329, 0.18, None),
        (2168.35, 7.08, (1.76385, 48.5)),
        (-122.037, d18, None),
        (-230.314, 1.2, (1.59522, 67.7)),
        (44.448, 3.43, None),  # 20
        (-441.532, 0.83, (1.59522, 67.7)),
        (90.94, 1.66, None),
        (-229.868, 2.67, (1.85478, 24.8)),
        (-56.164, 0.83, (1.59522, 67.7)),
        (70.262, d25, None),  # 25
        (-42.35, 0.83, (1.804, 46.5)),
        (51.25, 2.25, (1.89286, 20.4)),
        (225.727, d28, None),
        (INF, 0.92, None),  # 29: stop
        (49.882, 5.22, (1.6968, 55.5)),  # 30
        (-127.991, d31, None),
        (73.182, 6.94, (1.58913, 61.1)),
        (-73.456, 0.18, None),
        (81.472, 7.85, (1.48749, 70.2)),
        (-38.239, 1.11, (2.00069, 25.5)),  # 35
        (-197.354, 0.18, None),
        (47.174, 7.59, (1.51823, 58.9)),
        (-66.743, 1.01, (1.79952, 42.2)),
        (28.931, 14.97, None),
        (78.871, 7.66, (1.48749, 70.2)),  # 40
        (-30.422, 0.37, None),
        (685.122, 5.4, (1.92286, 18.9)),
        (-35.07, 0.83, (1.883, 40.8)),
        (1100.789, 5.63, None),
        (121.84, 6.46, (1.43875, 94.7)),  # 45
        (-24.188, 0.92, (2.001, 29.1)),
        (65.081, 0.65, None),
        (43.455, 7.25, (1.58913, 61.1)),
        (-53.992, 39.69, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11435564B2/embodiment-2")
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
