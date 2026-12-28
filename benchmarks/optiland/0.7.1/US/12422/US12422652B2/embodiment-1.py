"""US12422652B2/embodiment-1: zoom lens, 29 elements, 15.4 to 120 mm, f/2.72 to 3.65. Optiland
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

POSITIONS = {  # focal length, F-number, half field, d18, d25, d28, d33
    1: (15.4, 2.72, 43.86, 1.15, 39.95, 10.52, 9.5),
    2: (45.0, 2.71, 18.21, 37.22, 4.59, 14.59, 4.72),
    3: (120.0, 3.65, 7.03, 55.04, 3.36, 0.79, 1.92),
}

ASPHERES = {  # surface: K, A3, A4, ... A16
    1: (-2.0, -1.81264e-06, 9.46087e-07, -2.33898e-08, 1.98046e-09, -1.25328e-10, 6.52397e-12, -2.69889e-13, 8.28901e-15, -1.52146e-16, -1.35643e-19, 8.26328e-20, -1.86398e-21, 1.72135e-23, -5.54763e-26),
    8: (-1.02997, -3.10939e-07, 5.4863e-07, -1.89555e-09, 2.34979e-10, -1.00407e-11, -1.89359e-15, 1.71125e-14, -6.91188e-16, 1.12862e-17, -7.25113e-20, 0.0, 0.0, 0.0, 0.0),
    19: (-2.00013, -1.29064e-06, 4.92053e-06, -9.34903e-08, -5.35701e-08, 1.78894e-08, -2.79944e-09, 2.53904e-10, -1.33097e-11, 3.63938e-13, -3.74615e-15, 0.0, 0.0, 0.0, 0.0),
    29: (0.899851, -3.97104e-07, -2.76907e-06, 2.76818e-07, -1.0624e-07, 2.21858e-08, -2.88426e-09, 2.43469e-10, -1.28512e-11, 3.4627e-13, 1.83249e-15, -4.90518e-16, 1.77924e-17, -3.48843e-19, 3.66574e-21),
}  # fmt: skip


def rows(d18, d25, d28, d33):
    """Surfaces 1 to 50: radius, thickness, (index, Abbe number)."""
    return [
        (4757.03, 2.8, (1.801, 35)),  # 1
        (43.063, 27.48, None),
        (-75.597, 2.2, (1.63854, 55.4)),
        (239.886, 0.15, None),
        (157.499, 7.69, (1.95906, 17.5)),  # 5
        (-383.207, 1.13, None),
        (200.472, 13.03, (1.53775, 74.7)),
        (-92.576, 5.51, None),
        (270.694, 10.71, (1.48749, 70.2)),
        (-95.188, 2.1, (1.84666, 23.8)),  # 10
        (-199.911, 0.2, None),
        (145.369, 2.1, (1.80518, 25.4)),
        (56.865, 13.53, (1.43875, 94.7)),
        (-1365.08, 0.2, None),
        (206.147, 6.0, (1.43387, 95.1)),  # 15
        (-334.432, 0.2, None),
        (186.419, 8.81, (1.76385, 48.5)),
        (-138.559, d18, None),
        (113.971, 1.25, (2.001, 29.1)),
        (24.186, 6.46, None),  # 20
        (-41.222, 0.9, (1.59522, 67.7)),
        (30.642, 6.03, (1.85478, 24.8)),
        (-62.383, 3.17, None),
        (-25.353, 0.9, (1.83481, 42.7)),
        (-44.36, d25, None),  # 25
        (-37.021, 0.9, (1.603, 65.4)),
        (98.137, 2.03, (1.85478, 24.8)),
        (728.324, d28, None),
        (70.998, 6.13, (1.90525, 35)),
        (-103.934, 0.2, None),  # 30
        (-315.843, 1.2, (1.95375, 32.3)),
        (166.347, 3.47, (1.618, 63.3)),
        (-137.368, d33, None),
        (INF, 1.8, None),  # 34: stop
        (168.02, 1.8, (2.001, 29.1)),  # 35
        (49.624, 8.61, (1.497, 81.5)),
        (-58.231, 0.2, None),
        (88.195, 6.21, (1.51633, 64.1)),
        (-53.581, 2.0, (1.83481, 42.7)),
        (243.63, 41.99, None),  # 40
        (64.451, 8.16, (1.43875, 94.7)),
        (-49.102, 4.2, None),
        (255.432, 7.95, (1.8081, 22.8)),
        (-35.562, 1.1, (2.001, 29.1)),
        (-1466.352, 1.0, None),  # 45
        (161.235, 10.33, (1.51742, 52.4)),
        (-26.752, 1.2, (1.8919, 37.1)),
        (51.269, 0.72, None),
        (37.558, 10.15, (1.48749, 70.2)),
        (-58.875, 42.54, None),  # 50
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12422652B2/embodiment-1")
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
