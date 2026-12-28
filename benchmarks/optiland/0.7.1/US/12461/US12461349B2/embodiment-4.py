"""US12461349B2/embodiment-4: zoom lens, 30 elements, 15.44 to 119.91 mm, f/2.72 to 3.64. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 36

POSITIONS = {  # focal length, F-number, half field, d18, d20, d27, d30, d35
    1: (15.44, 2.72, 43.78, 0.2, 0.2, 40.04, 10.98, 8.15),
    2: (45.0, 2.71, 18.21, 3.42, 33.45, 4.61, 14.88, 3.21),
    3: (119.91, 3.64, 7.04, 5.64, 49.26, 3.0, 1.25, 0.43),
}

ASPHERES = {  # surface: K, A3, A4, ... A16
    1: (7004.8, -1.86549e-06, 9.51609e-07, -2.27145e-08, 1.9758e-09, -1.25197e-10, 6.52069e-12, -2.7001e-13, 8.28787e-15, -1.52123e-16, -1.34742e-19, 8.26404e-20, -1.86371e-21, 1.72143e-23, -5.56733e-26),
    8: (-0.983875, -3.49559e-07, 5.58212e-07, -1.88499e-09, 2.33392e-10, -9.76444e-12, -1.03515e-14, 1.68014e-14, -6.66003e-16, 1.07709e-17, -6.91678e-20, 0.0, 0.0, 0.0, 0.0),
    21: (-2.62554, -1.26397e-06, 4.86589e-06, -1.07426e-07, -5.09761e-08, 1.74468e-08, -2.7668e-09, 2.5389e-10, -1.34027e-11, 3.6695e-13, -3.76425e-15, 0.0, 0.0, 0.0, 0.0),
    31: (1.08794, -5.01326e-07, -2.82003e-06, 2.7502e-07, -1.06778e-07, 2.22692e-08, -2.88788e-09, 2.43452e-10, -1.28476e-11, 3.46348e-13, 1.81725e-15, -4.90775e-16, 1.7862e-17, -3.49718e-19, 3.62335e-21),
}  # fmt: skip


def rows(d18, d20, d27, d30, d35):
    """Surfaces 1 to 52: radius, thickness, (index, Abbe number)."""
    return [
        (6717.361, 2.8, (1.801, 35)),  # 1
        (43.08, 27.75, None),
        (-76.176, 2.2, (1.63854, 55.4)),
        (241.633, 0.15, None),
        (158.849, 7.85, (1.95906, 17.5)),  # 5
        (-380.261, 1.13, None),
        (198.447, 13.49, (1.53775, 74.7)),
        (-92.893, 5.48, None),
        (259.763, 10.83, (1.48749, 70.2)),
        (-95.738, 2.1, (1.84666, 23.8)),  # 10
        (-197.444, 0.2, None),
        (144.348, 2.1, (1.80518, 25.4)),
        (56.582, 14.65, (1.43875, 94.7)),
        (-1244.83, 0.23, None),
        (206.292, 6.0, (1.43387, 95.1)),  # 15
        (-305.416, 0.2, None),
        (184.879, 8.81, (1.76385, 48.5)),
        (-141.503, d18, None),
        (167.429, 0.75, (1.43875, 94.7)),
        (137.803, d20, None),  # 20
        (114.833, 1.25, (2.001, 29.1)),
        (24.474, 6.38, None),
        (-42.263, 0.9, (1.59522, 67.7)),
        (30.711, 6.01, (1.85478, 24.8)),
        (-64.041, 3.28, None),  # 25
        (-25.593, 0.9, (1.83481, 42.7)),
        (-44.434, d27, None),
        (-36.74, 0.9, (1.603, 65.4)),
        (95.097, 2.06, (1.85478, 24.8)),
        (620.857, d30, None),  # 30
        (70.616, 6.23, (1.90525, 35)),
        (-102.845, 0.2, None),
        (-306.251, 1.2, (1.95375, 32.3)),
        (158.937, 3.53, (1.618, 63.3)),
        (-139.595, d35, None),  # 35
        (INF, 1.8, None),  # 36: stop
        (166.159, 1.31, (2.001, 29.1)),
        (50.551, 7.94, (1.497, 81.5)),
        (-59.763, 1.94, None),
        (88.99, 6.26, (1.51633, 64.1)),  # 40
        (-53.141, 1.35, (1.83481, 42.7)),
        (245.485, 40.51, None),
        (65.095, 8.72, (1.43875, 94.7)),
        (-47.915, 4.15, None),
        (258.388, 6.86, (1.8081, 22.8)),  # 45
        (-35.273, 1.1, (2.001, 29.1)),
        (-1390.05, 0.86, None),
        (156.334, 10.11, (1.51742, 52.4)),
        (-26.964, 1.2, (1.8919, 37.1)),
        (50.413, 0.51, None),  # 50
        (37.472, 8.43, (1.48749, 70.2)),
        (-58.875, 44.74, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12461349B2/embodiment-4")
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
