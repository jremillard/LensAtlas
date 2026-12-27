"""US10838181B2/example-3: zoom lens, 28 elements, 4.669 to 58.6 mm, f/1.87 to 2.67. Optiland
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

POSITIONS = {  # focal length, F-number, d21, d30, d33
    1: (4.669, 1.87, 0.946, 44.589, 9.755),
    2: (58.6, 2.67, 47.877, 5.525, 1.888),
}

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (0.0, 2.4289698e-06, -7.0948734e-10, 1.8400369e-13, -1.9841319e-17, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (0.0, -8.6137715e-07, -8.8814847e-11, -8.1921163e-13, 6.5175431e-16, 0.0, 0.0, 0.0, 0.0, 0.0),
    12: (0.0, 1.2893137e-06, 5.3694364e-10, -5.3621581e-12, 2.473623e-14, -7.0594049e-17, 1.2455064e-19, -1.3275621e-22, 7.8329842e-26, -1.9636133e-29),
    35: (0.0, -2.8554557e-06, 1.1390179e-09, 1.4753332e-12, -2.2307454e-14, 1.1238767e-16, -1.850958e-19, -6.9229294e-22, 3.1751527e-24, -3.4736721e-27),
}  # fmt: skip


def rows(d21, d30, d33):
    """Surfaces 1 to 54: radius, thickness, (index, Abbe number)."""
    return [
        (491.72708, 3.0, (1.8044, 39.59)),  # 1
        (32.48646, 17.015, None),
        (102.19013, 2.0, (1.53775, 74.7)),
        (59.57256, 13.998, None),
        (-64.01924, 1.893, (1.95375, 32.32)),  # 5
        (-170.06293, 0.3, None),
        (132.6154, 6.338, (1.84666, 23.78)),
        (-351.39852, 0.85, None),
        (32702.58028, 7.877, (1.55032, 75.5)),
        (-77.34602, 4.932, None),  # 10
        (165.64413, 6.958, (1.43875, 94.66)),
        (-144.37368, 6.137, None),
        (-55.04825, 1.8, (1.72342, 37.95)),
        (-77.27798, 0.12, None),
        (421.73782, 1.8, (1.95375, 32.32)),  # 15
        (76.15782, 16.478, (1.43875, 94.66)),
        (-52.03778, 0.12, None),
        (557.62883, 7.432, (1.43387, 95.18)),
        (-80.92849, 0.12, None),
        (52.75914, 4.855, (1.72916, 54.68)),  # 20
        (93.97302, d21, None),
        (49.437, 0.8, (2.001, 29.13)),
        (16.35852, 4.456, None),
        (-36.02716, 0.8, (1.91082, 35.25)),
        (33.33899, 5.878, (1.80518, 25.42)),  # 25
        (-16.039, 0.81, (1.755, 52.32)),
        (97.81106, 0.12, None),
        (35.46062, 5.431, (1.6668, 33.05)),
        (-19.14171, 0.8, (1.95375, 32.32)),
        (-75.77618, d30, None),  # 30
        (-33.66224, 0.81, (1.72916, 54.68)),
        (57.28783, 2.27, (1.92119, 23.96)),
        (708.34091, d33, None),
        (INF, 1.255, None),  # 34: stop
        (76.23532, 5.902, (1.788, 47.37)),  # 35
        (-56.75054, 0.12, None),
        (170.342, 5.116, (1.54072, 47.23)),
        (-38.96773, 1.0, (1.95375, 32.32)),
        (-166.16567, 35.877, None),
        (452.20173, 4.426, (1.92286, 20.88)),  # 40
        (-62.45449, 0.308, None),
        (47.89196, 6.201, (1.64, 60.08)),
        (-41.8339, 1.0, (1.95375, 32.32)),
        (26.02421, 1.373, None),
        (29.19409, 8.37, (1.55032, 75.5)),  # 45
        (-25.58576, 1.0, (1.95375, 32.32)),
        (-114.88148, 0.12, None),
        (87.09456, 5.632, (1.51633, 64.14)),
        (-33.33806, 0.2, None),
        (INF, 1.0, (1.51633, 64.14)),  # 50
        (INF, 4.94, None),
        (INF, 33.0, (1.60859, 46.44)),
        (INF, 13.2, (1.51633, 64.05)),
        (INF, 5.503, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US10838181B2/example-3")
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
    # From surface 49, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[48:-1])
    )
print(json.dumps(out))
