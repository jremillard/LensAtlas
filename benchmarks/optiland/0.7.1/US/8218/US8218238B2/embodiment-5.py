"""US8218238B2/embodiment-5: zoom lens, 17 elements, 4.23 to 6.09 mm, f/1.66 to 1.72. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 17

POSITIONS = {  # focal length, F-number, half field, d8, d16, d26, d31
    1: (4.23, 1.66, 35.62, 0.88, 49.08, 12.79, 5.49),
    2: (23.73, 2.34, 7.28, 35.83, 14.13, 9.0, 9.28),
    3: (84.4, 2.88, 2.06, 47.48, 2.48, 12.62, 5.66),
    4: (7.86, 1.81, 21.07, 17.19, 32.77, 11.28, 7.01),
    5: (45.62, 2.65, 3.8, 42.82, 7.14, 9.24, 9.04),
    6: (6.09, 1.72, 26.43, 11.13, 38.83, 11.9, 6.38),
}

ASPHERES = {  # surface: K, A3, A4, ... A12
    12: (-11.6571, 0.0, 5.6803e-05, 0.0, -1.22379e-07, 0.0, 1.89826e-09, 0.0, -5.02704e-12, 0.0, 7.81404e-14),
    22: (4.08781, 2.54702e-05, 0.0, -2.29925e-06, 0.0, -2.27696e-09, 0.0, 1.72745e-10, 0.0, -1.01287e-12, 0.0),
    23: (-5.08368, 6.93284e-06, 0.0, -3.98105e-06, 0.0, 2.52038e-08, 0.0, -8.35178e-11, 0.0, 0.0, 0.0),
    27: (-0.166559, 0.0, 2.11328e-05, 0.0, -2.23303e-07, 0.0, 1.90708e-09, 0.0, 2.13572e-11, 0.0, 0.0),
    28: (-7.41362, 0.0, 3.08633e-05, 0.0, -2.113e-07, 0.0, 2.17911e-09, 0.0, 2.15787e-11, 0.0, 0.0),
}  # fmt: skip


def rows(d8, d16, d26, d31):
    """Surfaces 1 to 37: radius, thickness, (index, Abbe number)."""
    return [
        (306.011, 3.2, (1.84666, 23.9)),  # 1
        (80.78, 1.61, None),
        (103.37, 7.87, (1.59319, 67.9)),
        (-420.277, 0.2, None),
        (59.881, 8.61, (1.497, 81.5)),  # 5
        (459.025, 0.2, None),
        (54.008, 4.55, (1.83481, 42.7)),
        (108.629, d8, None),
        (67.833, 1.15, (2.00069, 25.5)),
        (10.783, 3.9, None),  # 10
        (118.264, 1.0, (1.864, 40.6)),
        (30.37, 2.39, None),
        (-29.043, 0.85, (1.7725, 49.6)),
        (34.993, 0.78, None),
        (28.091, 3.1, (1.94595, 18)),  # 15
        (-59.09, d16, None),
        (INF, 2.73, None),  # 17: stop
        (89.649, 0.8, (1.883, 40.8)),
        (19.442, 4.2, (1.84666, 23.9)),
        (-15.026, 0.8, (2.0033, 28.3)),  # 20
        (66.525, 4.75, None),
        (46.261, 3.8, (1.58313, 59.4)),
        (-26.727, 0.2, None),
        (-188.475, 2.0, (1.48749, 70.2)),
        (-34.798, 0.8, (1.80518, 25.4)),  # 25
        (-240.893, d26, None),
        (30.582, 3.6, (1.58313, 59.4)),
        (-49.7, 0.2, None),
        (90.894, 0.9, (1.92286, 18.9)),
        (28.619, 3.5, (1.51633, 64.1)),  # 30
        (-37.266, d31, None),
        (INF, 0.8, (1.5242, 60)),
        (INF, 2.43, (1.544, 70)),
        (INF, 1.5, None),
        (INF, 20.0, (1.58913, 61.1)),  # 35
        (INF, 0.5, (1.49831, 65.1)),
        (INF, 0.5, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8218238B2/embodiment-5")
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
    # From surface 31, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[30:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
