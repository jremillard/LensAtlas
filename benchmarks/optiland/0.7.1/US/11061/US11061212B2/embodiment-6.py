"""US11061212B2/embodiment-6: zoom lens, 28 elements, 4.49 to 65 mm, f/1.9 to 2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 33

POSITIONS = {  # focal length, F-number, half field, d20, d24, d29, d32
    1: (4.49, 1.9, 50.74, 0.52, 5.73, 39.14, 14.02),
    2: (12.56, 1.9, 23.64, 27.58, 5.86, 9.23, 16.72),
    3: (65.0, 2.8, 4.84, 47.19, 5.96, 5.43, 0.82),
}

ASPHERES = {  # surface: K, A3, A4, ... A12
    10: (-0.970096, 1.442e-07, -1.78386e-08, 1.526e-09, -1.38943e-10, 1.692e-12, 7.02405e-14, 7.685e-17, -8.064e-18, 6.959e-19, -4.864e-20),
}  # fmt: skip


def rows(d20, d24, d29, d32):
    """Surfaces 1 to 53: radius, thickness, (index, Abbe number)."""
    return [
        (69.679, 2.5, (1.7725, 49.6)),  # 1
        (33.182, 22.59, None),
        (398.884, 1.8, (1.62, 64)),
        (45.488, 18.06, None),
        (-61.57, 1.7, (1.65, 55)),  # 5
        (-1703.311, 0.2, None),
        (173.125, 10.05, (1.6398, 34.5)),
        (-91.05, 0.59, None),
        (-117.139, 4.75, (1.59522, 67.7)),
        (-67.842, 4.88, None),  # 10
        (-1952.68, 10.94, (1.43875, 94.9)),
        (-64.688, 1.65, (1.90366, 31.3)),
        (-68.741, 2.58, None),
        (132.708, 1.65, (2.001, 29.1)),
        (61.552, 19.74, (1.43875, 94.9)),  # 15
        (-59.605, 0.2, None),
        (59.509, 3.84, (1.43387, 95.1)),
        (99.194, 0.2, None),
        (39.562, 5.82, (1.43875, 94.9)),
        (68.479, d20, None),  # 20
        (39.939, 0.8, (1.95375, 32.3)),
        (19.201, 1.33, None),
        (29.851, 0.8, (1.883, 40.8)),
        (13.283, d24, None),
        (-36.378, 2.79, (1.8081, 22.8)),  # 25
        (-15.364, 0.85, (1.883, 40.8)),
        (269.034, -0.27, None),
        (31.248, 3.86, (1.64769, 33.8)),
        (-49.947, d29, None),
        (-24.251, 0.8, (1.734, 51.5)),  # 30
        (48.41, 1.81, (1.8081, 22.8)),
        (-166.637, d32, None),
        (INF, 1.35, None),  # 33: stop
        (-1292.268, 2.72, (1.67003, 47.2)),
        (-51.439, 0.16, None),  # 35
        (319.414, 1.86, (1.62041, 60.3)),
        (-204.71, 0.16, None),
        (129.607, 6.09, (1.51633, 64.1)),
        (-30.536, 1.0, (1.883, 40.8)),
        (-66.734, 28.0, None),  # 40
        (50.184, 6.26, (1.56732, 42.8)),
        (-64.056, 2.03, None),
        (-366.276, 1.0, (1.883, 40.8)),
        (20.96, 6.95, (1.48749, 70.2)),
        (-125.781, 0.36, None),  # 45
        (254.951, 4.98, (1.497, 81.5)),
        (-19.762, 1.0, (1.883, 40.8)),
        (-61.821, 0.29, None),
        (80.291, 8.88, (1.497, 81.5)),
        (-30.664, 4.16, None),  # 50
        (INF, 33.0, (1.60859, 46.4)),
        (INF, 13.2, (1.51633, 64.1)),
        (INF, 4.97, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11061212B2/embodiment-6")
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
