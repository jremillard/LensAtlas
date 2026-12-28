"""US9715091B2/embodiment-3: zoom lens, 27 elements, 9 to 1080 mm, f/1.8 to 5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 29

POSITIONS = {  # focal length, F-number, half field, d10, d17, d24, d28, d53
    1: (9.0, 1.8, 31.43, 2.83, 281.46, 0.2, 3.0, 11.957632),
    2: (90.0, 1.8, 3.5, 152.47, 103.52, 9.97, 21.53, 11.970718),
    3: (1080.0, 5.6, 0.29, 199.72, 1.99, 35.19, 50.59, 12.047615),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (-4155620.0, 5.49974e-07, -1.72378e-10, 3.80646e-14),
    19: (-20.5037, -2.80466e-08, 5.63081e-11, -5.33471e-15),
    25: (4.98959, -1.20669e-07, -4.00844e-11, 6.62094e-15),
}  # fmt: skip


def rows(d10, d17, d24, d28, d53):
    """Surfaces 1 to 53: radius, thickness, (index, Abbe number)."""
    return [
        (7496.258, 6.0, (1.834, 37.2)),  # 1
        (344.164, 2.23, None),
        (349.736, 25.87, (1.43387, 95.1)),
        (-565.439, 26.59, None),
        (326.652, 19.74, (1.43387, 95.1)),  # 5
        (-4043.556, 0.25, None),
        (249.968, 20.07, (1.43387, 95.1)),
        (1915.03, 1.2, None),
        (211.501, 14.0, (1.497, 81.5)),
        (386.419, d10, None),  # 10
        (22316.175, 2.2, (2.0033, 28.3)),
        (50.78, 7.94, None),
        (-86.174, 1.4, (1.883, 40.8)),
        (47.377, 8.21, (1.95906, 17.5)),
        (-117.264, 2.5, None),  # 15
        (-61.921, 1.6, (1.7859, 44.2)),
        (285.78, d17, None),
        (158.865, 11.03, (1.5924, 68.3)),
        (-205.28, 0.5, None),
        (157.989, 11.74, (1.59282, 68.6)),  # 20
        (-254.407, 0.2, None),
        (108.777, 2.5, (1.84666, 23.8)),
        (58.188, 17.69, (1.43875, 94.9)),
        (-397.524, d24, None),
        (176.188, 3.5, (1.6668, 33)),  # 25
        (95.351, 0.14, None),
        (97.403, 8.53, (1.64, 60.1)),
        (5811.627, d28, None),
        (INF, 2.82, None),  # 29: stop
        (-119.198, 1.4, (1.816, 46.6)),  # 30
        (35.774, 0.2, None),
        (32.391, 4.9, (1.80809, 22.8)),
        (292.767, 6.1, None),
        (-51.576, 1.4, (1.883, 40.8)),
        (-237.871, 2.54, None),  # 35
        (-65.994, 1.8, (1.755, 52.3)),
        (117.42, 3.8, (1.84666, 23.8)),
        (2376.52, 3.03, None),
        (INF, 14.24, (1.62041, 60.3)),
        (148.949, 6.17, None),  # 40
        (1450.149, 6.97, (1.48749, 70.2)),
        (-36.614, 0.2, None),
        (-241.417, 1.6, (1.883, 40.8)),
        (42.402, 9.66, (1.497, 81.5)),
        (-44.507, 0.2, None),  # 45
        (434.659, 8.74, (1.56732, 42.8)),
        (-26.401, 1.6, (1.883, 40.8)),
        (-112.145, 0.2, None),
        (85.248, 7.85, (1.48749, 70.2)),
        (-43.428, 14.0, None),  # 50
        (INF, 33.0, (1.60859, 46.4)),
        (INF, 13.2, (1.51633, 64.2)),
        (INF, d53, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9715091B2/embodiment-3")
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
