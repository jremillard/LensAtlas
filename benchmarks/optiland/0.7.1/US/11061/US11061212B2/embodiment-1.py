"""US11061212B2/embodiment-1: zoom lens, 28 elements, 4.49 to 65 mm, f/1.9 to 2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 33

POSITIONS = {  # focal length, F-number, half field, d20, d29, d32
    1: (4.49, 1.9, 50.76, 0.55, 39.55, 14.4),
    2: (13.02, 1.9, 22.9, 27.55, 9.69, 17.26),
    3: (65.0, 2.8, 4.84, 45.74, 7.95, 0.81),
}

ASPHERES = {  # surface: K, A3, A4, ... A12
    10: (-0.91323, 1.442e-07, -1.61022e-07, 1.526e-09, -8.59771e-11, 1.692e-12, 1.62638e-14, 7.685e-17, -8.064e-18, 6.959e-19, -4.864e-20),
}  # fmt: skip


def rows(d20, d29, d32):
    """Surfaces 1 to 53: radius, thickness, (index, Abbe number)."""
    return [
        (82.406, 2.5, (1.7725, 49.6)),  # 1
        (35.111, 21.19, None),
        (354.167, 1.8, (1.6, 62)),
        (48.221, 17.34, None),
        (-71.699, 1.7, (1.95375, 32.3)),  # 5
        (-2103.745, 0.2, None),
        (177.749, 11.73, (1.78472, 25.7)),
        (-76.687, 0.62, None),
        (-100.226, 5.47, (1.59522, 67.7)),
        (-67.82, 7.35, None),  # 10
        (-130.225, 11.44, (1.43875, 94.9)),
        (-43.997, 1.65, (1.85478, 24.8)),
        (-61.268, 0.15, None),
        (96.513, 1.65, (1.83403, 37.2)),
        (56.224, 18.19, (1.43875, 94.9)),  # 15
        (-64.343, 0.2, None),
        (68.97, 4.45, (1.43387, 95.1)),
        (150.53, 0.2, None),
        (46.381, 6.33, (1.43875, 94.9)),
        (95.285, d20, None),  # 20
        (31.068, 0.8, (1.95375, 32.3)),
        (17.041, 2.2, None),
        (35.689, 0.8, (1.883, 40.8)),
        (15.881, 4.26, None),
        (-108.872, 3.88, (1.80518, 25.4)),  # 25
        (-12.611, 0.85, (1.883, 40.8)),
        (132.699, 1.77, None),
        (29.179, 2.14, (1.64769, 33.8)),
        (235.555, d29, None),
        (-23.688, 0.8, (1.734, 51.5)),  # 30
        (61.319, 1.76, (1.8081, 22.8)),
        (-122.616, d32, None),
        (INF, 1.39, None),  # 33: stop
        (-645.344, 2.71, (1.67003, 47.2)),
        (-49.989, 0.16, None),  # 35
        (666.614, 2.34, (1.62041, 60.3)),
        (-132.432, 0.16, None),
        (171.996, 6.22, (1.51633, 64.1)),
        (-28.413, 1.0, (1.883, 40.8)),
        (-61.925, 28.0, None),  # 40
        (52.217, 6.58, (1.56732, 42.8)),
        (-52.954, 2.03, None),
        (-145.518, 1.0, (1.883, 40.8)),
        (23.148, 7.44, (1.48749, 70.2)),
        (-104.401, 0.36, None),  # 45
        (317.592, 7.53, (1.497, 81.5)),
        (-19.722, 1.0, (1.883, 40.8)),
        (-60.153, 0.29, None),
        (70.582, 6.01, (1.497, 81.5)),
        (-33.753, 4.16, None),  # 50
        (INF, 33.0, (1.60859, 46.4)),
        (INF, 13.2, (1.51633, 64.1)),
        (INF, 4.95, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11061212B2/embodiment-1")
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
