"""US9588323B2/example-1: zoom lens, 30 elements, 25 to 125 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 33  # not given in the patent

POSITIONS = {  # focal length, F-number, half field, d19, d29, d32
    1: (25.0, 2.9, 29.42, 5.03, 61.57, 12.12),
    2: (125.0, 2.9, 6.44, 70.53, 3.16, 5.02),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, 6.74663e-09, 5.74003e-13, 4.57795e-15, -1.21425e-18, -5.93047e-23, 3.27904e-26, 3.01722e-30),
    8: (0.0, 1.1126e-07, -2.86288e-12, 2.20866e-15, -9.09716e-19, 5.82976e-23, 7.08954e-26, -2.02507e-29),
}  # fmt: skip


def rows(d19, d29, d32):
    """Surfaces 1 to 55: radius, thickness, (index, Abbe number)."""
    return [
        (911.475, 4.5, (1.7725, 49.6)),  # 1
        (70.091, 25.21, None),
        (-298.958, 4.2, (1.6516, 58.5)),
        (479.689, 1.0, None),
        (139.728, 7.86, (1.80809, 22.8)),  # 5
        (249.448, 6.04, None),
        (246.156, 12.57, (1.48749, 70.2)),
        (-392.58, 0.2, None),
        (335.038, 3.7, (1.801, 35)),
        (167.705, 9.41, (1.43875, 94.9)),  # 10
        (388.693, 14.73, None),
        (287.452, 15.83, (1.497, 81.5)),
        (-167.848, 0.2, None),
        (126.264, 3.5, (1.801, 35)),
        (75.512, 1.7, None),  # 15
        (77.716, 30.51, (1.43875, 94.9)),
        (-133.309, 0.2, None),
        (140.368, 10.02, (1.618, 63.3)),
        (324.842, d19, None),
        (50.717, 2.0, (1.7725, 49.6)),  # 20
        (33.561, 9.07, None),
        (-69.598, 2.0, (1.60311, 60.6)),
        (50.664, 7.79, None),
        (-63.254, 5.39, (1.72047, 34.7)),
        (-35.905, 1.15, None),  # 25
        (-36.198, 2.0, (1.618, 63.3)),
        (602.025, 0.2, None),
        (98.362, 5.22, (1.72047, 34.7)),
        (-203.314, d29, None),
        (-80.519, 1.7, (1.7725, 49.6)),  # 30
        (148.442, 4.28, (1.84666, 23.8)),
        (-711.419, d32, None),
        (INF, 2.7, None),  # 33: stop
        (-276.05, 4.37, (1.64, 60.1)),
        (-85.467, 0.2, None),  # 35
        (232.219, 4.85, (1.64, 60.1)),
        (-284.206, 0.2, None),
        (88.258, 8.99, (1.64, 60.1)),
        (-67.152, 1.94, (1.68893, 31.1)),
        (591.515, 0.2, None),  # 40
        (62.22, 5.3, (1.64, 60.1)),
        (84.322, 28.82, None),
        (-187.346, 6.96, (1.84666, 23.8)),
        (-32.033, 1.7, (1.883, 40.8)),
        (76.406, 2.99, None),  # 45
        (40.475, 8.18, (1.48749, 70.2)),
        (-97.483, 6.41, None),
        (200.529, 1.7, (1.8061, 33.3)),
        (36.319, 7.79, (1.48749, 70.2)),
        (-146.099, 0.2, None),  # 50
        (42.715, 12.89, (1.48749, 70.2)),
        (-30.343, 1.7, (1.78472, 25.7)),
        (40.764, 10.04, None),
        (61.976, 7.88, (1.80809, 22.8)),
        (-119.359, 50.0, None),  # 55
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9588323B2/example-1")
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
