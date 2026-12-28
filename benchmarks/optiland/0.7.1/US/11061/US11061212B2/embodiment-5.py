"""US11061212B2/embodiment-5: zoom lens, 28 elements, 4.49 to 65 mm, f/1.9 to 2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 33

POSITIONS = {  # focal length, F-number, half field, d20, d22, d29, d32
    1: (4.49, 1.9, 50.76, 0.48, 1.65, 39.16, 13.97),
    2: (12.58, 1.9, 23.62, 27.68, 1.45, 9.22, 16.91),
    3: (65.0, 2.8, 4.84, 47.38, 1.3, 5.81, 0.76),
}

ASPHERES = {  # surface: K, A3, A4, ... A12
    10: (-1.06487, 1.442e-07, -5.74176e-08, 1.526e-09, -1.41818e-10, 1.692e-12, 7.31155e-14, 7.685e-17, -8.064e-18, 6.959e-19, -4.864e-20),
}  # fmt: skip


def rows(d20, d22, d29, d32):
    """Surfaces 1 to 53: radius, thickness, (index, Abbe number)."""
    return [
        (69.475, 2.5, (1.7725, 49.6)),  # 1
        (33.196, 22.53, None),
        (383.131, 1.8, (1.65, 55)),
        (46.518, 18.03, None),
        (-61.278, 1.7, (1.62, 64)),  # 5
        (-1632.221, 0.2, None),
        (170.134, 10.15, (1.6398, 34.5)),
        (-91.834, 0.65, None),
        (-117.331, 4.74, (1.59522, 67.7)),
        (-68.469, 5.09, None),  # 10
        (-2154.454, 11.13, (1.43875, 94.9)),
        (-63.404, 1.65, (1.90366, 31.3)),
        (-68.577, 2.59, None),
        (133.305, 1.65, (2.001, 29.1)),
        (61.517, 19.5, (1.43875, 94.9)),  # 15
        (-60.184, 0.2, None),
        (59.235, 3.89, (1.43387, 95.1)),
        (98.298, 0.2, None),
        (39.66, 5.82, (1.43875, 94.9)),
        (69.236, d20, None),  # 20
        (39.423, 0.8, (1.95375, 32.3)),
        (18.904, d22, None),
        (30.17, 0.8, (1.883, 40.8)),
        (13.285, 5.75, None),
        (-34.483, 3.33, (1.8081, 22.8)),  # 25
        (-15.137, 0.85, (1.883, 40.8)),
        (364.489, -0.25, None),
        (32.683, 2.99, (1.64769, 33.8)),
        (-46.401, d29, None),
        (-24.128, 0.8, (1.734, 51.5)),  # 30
        (55.406, 1.79, (1.8081, 22.8)),
        (-136.524, d32, None),
        (INF, 1.28, None),  # 33: stop
        (-2573.742, 2.8, (1.67003, 47.2)),
        (-49.764, 0.16, None),  # 35
        (245.391, 2.11, (1.62041, 60.3)),
        (-299.292, 0.16, None),
        (150.335, 6.06, (1.51633, 64.1)),
        (-30.02, 1.0, (1.883, 40.8)),
        (-66.021, 28.0, None),  # 40
        (49.868, 6.31, (1.56732, 42.8)),
        (-63.723, 2.03, None),
        (-384.6, 1.0, (1.883, 40.8)),
        (20.866, 8.22, (1.48749, 70.2)),
        (-121.266, 0.36, None),  # 45
        (277.2, 4.95, (1.497, 81.5)),
        (-19.882, 1.0, (1.883, 40.8)),
        (-62.644, 0.29, None),
        (79.921, 8.86, (1.497, 81.5)),
        (-30.756, 4.16, None),  # 50
        (INF, 33.0, (1.60859, 46.4)),
        (INF, 13.2, (1.51633, 64.1)),
        (INF, 4.97, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11061212B2/embodiment-5")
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
