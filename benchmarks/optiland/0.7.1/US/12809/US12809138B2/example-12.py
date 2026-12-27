"""US12809138B2/example-12: zoom lens, 11 elements, 14.43 to 29.1 mm, f/4.1 to 6.16. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d10, d19, d21
    1: (14.43, 4.1, 43.42, 16.17, 1.57, 6.72),
    2: (20.17, 5.0, None, 8.49, 0.8, 15.18),
    3: (29.1, 6.16, None, 0.8, 3.54, 20.12),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -1.53281e-04, 1.08426e-06, -4.18904e-09),
    4: (0.0, -2.14777e-04, 1.34839e-06, -7.81236e-09),
    20: (0.0, 6.82662e-04, -2.35509e-06, -8.17593e-08),
    21: (0.0, 7.1447e-04, -3.68516e-06, -2.76365e-08),
}  # fmt: skip


def rows(d10, d19, d21):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (333.322, 1.0, (1.59145, 68.4)),  # 1
        (14.457, 2.17, None),
        (16.664, 1.75, (1.5311, 55.9)),
        (13.429, 3.12, None),
        (72.731, 0.99, (1.4383, 95)),  # 5
        (15.506, 1.36, None),
        (18.208, 3.08, (1.80652, 46.7)),
        (82.353, 2.05, None),
        (-59.712, 1.0, (1.43846, 94.8)),
        (1265.032, d10, None),  # 10
        (16.222, 1.79, (1.69462, 57.7)),
        (-120.338, 0.8, None),
        (INF, 0.8, None),  # 13: stop
        (8.92, 1.59, (1.51616, 79.3)),
        (24.467, 0.35, None),  # 15
        (-291.423, 1.0, (1.60753, 37.9)),
        (7.73, 2.37, None),
        (15.894, 1.71, (1.43787, 95.3)),
        (-25.062, d19, None),
        (-20.249, 1.28, (1.5311, 55.9)),  # 20
        (-67.405, d21, None),
        (1468.914, 4.86, (1.49667, 81.9)),
        (-26.178, 13.1, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12809138B2/example-12")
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
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
