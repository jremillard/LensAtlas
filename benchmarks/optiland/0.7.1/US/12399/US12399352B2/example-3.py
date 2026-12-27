"""US12399352B2/example-3: zoom lens, 14 elements, 18.58 to 53.71 mm, f/4.12 to 6.48. Optiland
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

POSITIONS = {  # focal length, F-number, half field, d2, d10, d13, d16, d21, d23, d25, d27
    1: (18.58, 4.12, 48.12, 0.68, 29.09, 3.27, 1.29, 2.86, 7.39, 2.76, 17.48),
    2: (32.05, 5.11, None, 12.12, 10.59, 2.82, 1.74, 2.62, 7.63, 14.94, 18.34),
    3: (53.71, 6.48, None, 30.02, 1.2, 2.27, 2.29, 1.18, 9.07, 33.51, 18.85),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    24: (0.0, -5.69002e-05, 6.85123e-07, -1.19315e-08, 5.69105e-11),
    25: (0.0, -4.72971e-05, 4.93848e-07, -7.65618e-09, 3.03899e-11),
}  # fmt: skip


def rows(d2, d10, d13, d16, d21, d23, d25, d27):
    """Surfaces 1 to 27: radius, thickness, (index, Abbe number)."""
    return [
        (99.488, 4.01, (1.62299, 58.1)),  # 1
        (787.505, d2, None),
        (93.036, 1.5, (1.881, 40.1)),
        (21.56, 4.33, None),
        (67.274, 1.3, (1.7725, 49.6)),  # 5
        (18.92, 6.91, None),
        (-46.884, 1.2, (1.497, 81.6)),
        (49.769, 0.25, None),
        (34.412, 5.29, (1.91082, 35.3)),
        (-116.738, d10, None),  # 10
        (25.538, 3.01, (1.8042, 46.5)),
        (130.744, 2.0, None),
        (INF, d13, None),  # 13: stop
        (22.282, 4.28, (1.61772, 49.8)),
        (-25.543, 0.7, (1.90366, 31.3)),  # 15
        (20.283, d16, None),
        (26.54, 0.9, (1.8707, 40.7)),
        (15.778, 4.02, (1.55032, 75.5)),
        (-53.046, 0.5, None),
        (48.504, 3.69, (1.90366, 31.3)),  # 20
        (-128.074, d21, None),
        (39.053, 1.2, (1.8707, 40.7)),
        (18.982, d23, None),
        (-97.282, 2.5, (1.5311, 55.9)),
        (-63.1, d25, None),  # 25
        (-51.286, 3.72, (1.54072, 47.2)),
        (-36.73, d27, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12399352B2/example-3")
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
