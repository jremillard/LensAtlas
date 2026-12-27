"""US9134517B2/example-3: zoom lens, 15 elements, 12.62 to 121.77 mm, f/4.01 to 6.36. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 18

POSITIONS = {  # focal length, F-number, half field, d7, d15, d21, d23
    1: (12.62, 4.01, 45.69, 0.88, 25.48, 2.83, 6.09),
    2: (39.2, 5.27, None, 19.1, 10.68, 6.29, 19.19),
    3: (121.77, 6.36, None, 36.95, 0.3, 13.52, 22.0),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (0.0, 1.74904e-05, -9.35426e-08, 1.48532e-10),
    9: (0.08, 5.18402e-07, -2.49219e-08, -9.25312e-10),
    15: (0.0, -1.60054e-05, -4.62673e-08, -5.5659e-10),
    16: (-1.035, 2.54138e-05, 1.62408e-07, 1.26002e-10),
    17: (0.0, 4.37606e-05, 0.0, 0.0),
    22: (0.0, -1.31531e-04, 0.0, 0.0),
    23: (0.0, -9.70573e-05, -6.06344e-07, 0.0),
}  # fmt: skip


def rows(d7, d15, d21, d23):
    """Surfaces 1 to 30: radius, thickness, (index, Abbe number)."""
    return [
        (100.0, 1.2, (2.00069, 25.46)),  # 1
        (50.93, 3.15, (1.497, 81.61)),
        (78.946, 0.29, None),
        (61.534, 3.81, (1.72916, 54.68)),
        (383.781, 0.3, None),  # 5
        (45.278, 3.7, (1.6516, 58.55)),
        (143.253, d7, None),
        (588.995, 1.0, (1.88202, 37.22)),
        (10.902, 5.02, None),
        (-30.0, 1.0, (1.883, 40.76)),  # 10
        (-174.262, 0.3, None),
        (68.293, 2.86, (1.94595, 17.98)),
        (-33.4, 0.68, None),
        (-23.0, 1.0, (1.88202, 37.22)),
        (-63.425, d15, None),  # 15
        (12.933, 3.18, (1.58313, 59.38)),
        (-65.666, 1.0, None),
        (INF, 2.0, None),  # 18: stop
        (19.661, 1.0, (1.90366, 31.32)),
        (8.278, 3.83, (1.48749, 70.23)),  # 20
        (-30.597, d21, None),
        (431.714, 1.0, (1.52542, 55.78)),
        (12.418, d23, None),
        (-56.046, 3.56, (1.497, 81.61)),
        (-19.695, 0.3, None),  # 25
        (-82.936, 1.0, (1.90366, 31.32)),
        (989.114, 3.04, (1.497, 81.61)),
        (-40.0, 12.34, None),
        (INF, 2.66, (1.51633, 64.14)),
        (INF, 1.0, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9134517B2/example-3")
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


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
for position, (focal, f_number, angle, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
