"""US9207439B2/embodiment-3: zoom lens, 28 elements, 4.65 to 60.43 mm, f/1.9 to 2.8. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 33

POSITIONS = {  # focal length, F-number, half field, d20, d27, d29, d32
    1: (4.65, 1.9, 49.79, 0.97, 0.33, 39.34, 11.55),
    2: (29.63, 1.9, 10.52, 37.97, 1.03, 1.13, 12.05),
    3: (60.43, 2.8, 5.2, 43.5, 0.34, 7.39, 0.95),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    10: (0.916806, 1.06653e-06, 4.77333e-10, 7.02528e-13, -6.33716e-16, 5.87519e-19),
}  # fmt: skip


def rows(d20, d27, d29, d32):
    """Surfaces 1 to 53: radius, thickness, (index, Abbe number)."""
    return [
        (91.506, 2.5, (1.7725, 49.6)),  # 1
        (33.027, 18.2, None),
        (211.834, 1.8, (1.816, 46.6)),
        (54.197, 13.7, None),
        (-82.253, 1.7, (1.816, 46.6)),  # 5
        (628.489, 0.2, None),
        (110.105, 6.61, (1.80518, 25.4)),
        (-1149.207, 5.2, None),
        (-134.501, 8.2, (1.60311, 60.6)),
        (-51.776, 5.18, None),  # 10
        (-461.386, 9.91, (1.43875, 94.9)),
        (-55.551, 1.65, (1.80518, 25.4)),
        (-85.336, 3.06, None),
        (75.564, 1.65, (1.834, 37.2)),
        (49.424, 18.8, (1.43875, 94.9)),  # 15
        (-80.251, 0.2, None),
        (255.375, 5.83, (1.43387, 95.1)),
        (-182.79, 0.2, None),
        (52.837, 5.34, (1.60311, 60.6)),
        (108.886, d20, None),  # 20
        (28.575, 0.8, (1.883, 40.8)),
        (17.674, 4.37, None),
        (54.391, 1.0, (1.883, 40.8)),
        (15.688, 6.4, None),
        (-26.632, 3.77, (1.80518, 25.4)),  # 25
        (-13.763, 0.85, (1.883, 40.8)),
        (-88.755, d27, None),
        (57.49, 2.18, (1.72825, 28.5)),
        (-89.632, d29, None),
        (-30.508, 0.8, (1.734, 51.5)),  # 30
        (48.899, 2.05, (1.80809, 22.8)),
        (-194.327, d32, None),
        (INF, 1.46, None),  # 33: stop
        (-285.206, 2.86, (1.67003, 47.2)),
        (-41.319, 0.1, None),  # 35
        (105.009, 2.49, (1.64, 60.1)),
        (-120.482, 0.2, None),
        (43.749, 6.43, (1.51633, 64.1)),
        (-43.154, 1.0, (1.883, 40.8)),
        (169.018, 30.05, None),  # 40
        (-64.12, 4.12, (1.56732, 42.8)),
        (-34.235, 1.95, None),
        (-30605.234, 1.0, (1.883, 40.8)),
        (18.874, 8.87, (1.51633, 64.1)),
        (-43.522, 0.3, None),  # 45
        (62.813, 7.65, (1.48749, 70.2)),
        (-25.472, 1.0, (1.883, 40.8)),
        (-1771.059, 0.19, None),
        (56.592, 8.8, (1.48749, 70.2)),
        (-26.889, 3.34, None),  # 50
        (INF, 33.0, (1.60859, 46.4)),
        (INF, 13.2, (1.5168, 64.2)),
        (INF, 5.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9207439B2/embodiment-3")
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
