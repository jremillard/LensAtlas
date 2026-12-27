"""US8149297B2/embodiment-1: zoom lens, 12 elements, 4.301 to 47.438 mm, f/3.28 to 5.09. Optiland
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

POSITIONS = {  # focal length, F-number, half field, d6, d12, d19, d21, d23
    1: (4.3007, 3.27846, 42.8104, 0.305, 15.218, 4.1289, 3.7055, 0.875403),
    2: (13.8388, 4.28177, None, 8.7502, 4.9127, 3.9787, 8.5621, 0.869128),
    3: (47.4383, 5.08881, None, 18.1095, 1.24, 12.8898, 2.8635, 0.865877),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    16: (-0.228822, -1.79052e-03, -2.03953e-04, 6.65739e-05, -2.75026e-05, 5.38981e-06, -5.53822e-07, 2.31265e-08),
    20: (0.0, -7.84816e-04, 6.11566e-05, -8.70671e-06, 2.07853e-07, 1.30642e-08, -4.9535e-10, 9.73908e-14),
    21: (0.0, -9.08686e-04, 7.9905e-05, -1.33973e-05, 7.26054e-07, -1.80771e-08, 3.95939e-10, -6.83275e-12),
}  # fmt: skip


def rows(d6, d12, d19, d21, d23):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (28.995, 0.75, (1.84666, 23.8)),  # 1
        (19.061, 0.01, (1.56732, 42.8)),
        (19.061, 2.847, (1.497, 81.6)),
        (106.498, 0.15, None),
        (19.937, 2.179, (1.72916, 54.7)),  # 5
        (66.383, d6, None),
        (46.758, 0.4, (1.883, 40.8)),
        (5.204, 2.92, None),
        (-27.856, 0.4, (1.7859, 43.9)),
        (12.367, 0.475, None),  # 10
        (10.232, 1.341, (1.94595, 18)),
        (48.882, d12, None),
        (INF, 0.3, None),  # 13: stop
        (4.297, 1.767, (1.497, 81.6)),
        (8241.759, 1.156, None),  # 15
        (8.402, 1.399, (1.80359, 40.8)),
        (50.506, 0.01, (1.56732, 42.8)),
        (50.506, 0.4, (1.84666, 23.8)),
        (5.31, d19, None),
        (11.714, 1.578, (1.51788, 70.1)),  # 20
        (-1903.051, d21, None),
        (INF, 0.78, (1.5168, 64.2)),
        (INF, d23, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8149297B2/embodiment-1")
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
