"""US11860347B2/example-3: zoom lens, 29 elements, 19.31 to 154.47 mm, f/2.8 to 3.52. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 31

POSITIONS = {  # focal length, F-number, half field, d18, d27, d30
    1: (19.31, 2.8, 37.47, 0.39, 41.79, 9.4),
    2: (38.62, 2.8, 20.97, 21.49, 17.03, 13.05),
    3: (67.58, 2.8, 12.35, 33.49, 5.4, 12.69),
    4: (106.2, 2.8, 7.93, 40.61, 2.82, 8.15),
    5: (154.47, 3.52, 5.47, 44.85, 5.82, 0.9),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    8: (0.633538, 2.13961e-07, 2.49684e-11, -1.21667e-13, 2.02965e-16, -1.87004e-19, 8.67842e-23, -1.59245e-26),
    19: (1.60063, -3.65682e-07, -5.37872e-09, -6.29839e-12, 2.76307e-13, -2.46779e-15, 8.97129e-18, -1.2133e-20),
}  # fmt: skip


def rows(d18, d27, d30):
    """Surfaces 1 to 51: radius, thickness, (index, Abbe number)."""
    return [
        (303.002, 3.2, (1.7725, 49.6)),  # 1
        (55.228, 24.25, None),
        (-109.283, 2.7, (1.7725, 49.6)),
        (-949.635, 0.2, None),
        (120.281, 5.64, (1.92286, 20.9)),  # 5
        (250.546, 2.0, None),
        (217.047, 12.08, (1.62041, 60.3)),
        (-138.331, 5.92, None),
        (1402.427, 9.79, (1.497, 81.5)),
        (-98.925, 2.5, (1.8, 29.8)),  # 10
        (-265.35, 0.2, None),
        (149.654, 2.5, (1.738, 32.3)),
        (55.521, 16.88, (1.497, 81.5)),
        (-472.637, 2.14, None),
        (129.099, 10.7, (1.53775, 74.7)),  # 15
        (-169.638, 0.2, None),
        (81.356, 6.42, (1.76385, 48.5)),
        (200.443, d18, None),
        (52.241, 1.2, (1.883, 40.8)),
        (18.862, 4.87, None),  # 20
        (170.42, 4.31, (1.84666, 23.8)),
        (-33.527, 0.7, (1.7725, 49.6)),
        (72.187, 4.0, None),
        (-24.222, 0.7, (1.72916, 54.7)),
        (432.864, 0.16, None),  # 25
        (67.073, 4.0, (1.65412, 39.7)),
        (-59.181, d27, None),
        (-35.29, 0.9, (1.6516, 58.5)),
        (116.27, 2.49, (1.8081, 22.8)),
        (-575.295, d30, None),  # 30
        (INF, 1.3, None),  # 31: stop
        (301.771, 4.29, (1.883, 40.8)),
        (-67.262, 0.2, None),
        (109.597, 3.96, (1.618, 63.3)),
        (-150.077, 0.2, None),  # 35
        (57.148, 6.62, (1.497, 81.5)),
        (-59.469, 1.2, (2.001, 29.1)),
        (223.233, 0.2, None),
        (48.443, 4.59, (1.69895, 30.1)),
        (487.377, 1.1, (2.001, 29.1)),  # 40
        (57.601, 38.0, None),
        (60.027, 5.35, (1.6935, 50.8)),
        (-76.297, 4.48, None),
        (34.496, 6.61, (1.43875, 94.7)),
        (-47.0, 1.0, (2.00069, 25.5)),  # 45
        (34.733, 1.49, None),
        (55.901, 8.03, (1.8081, 22.8)),
        (-23.568, 1.0, (1.883, 40.8)),
        (50.832, 0.2, None),
        (33.376, 5.58, (1.43875, 94.7)),  # 50
        (-89.349, 45.42, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11860347B2/example-3")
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
