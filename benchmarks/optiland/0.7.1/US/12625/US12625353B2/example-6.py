"""US12625353B2/example-6: zoom lens, 10 elements, 14.4 to 29.1 mm, f/4.1 to 6.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d4, d13, d17
    1: (14.4, 4.1, 43.43, 20.42, 1.45, 1.75),
    2: (20.26, 5.11, None, 12.64, 1.83, 9.14),
    3: (29.1, 6.4, None, 4.87, 4.99, 13.76),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-0.986026, 8.02238e-05, 1.02101e-07, 1.2611e-09),
    16: (0.0, 1.91375e-04, 4.24667e-06, -7.26056e-08),
    17: (0.0, 1.29126e-04, 2.06861e-06, -4.10995e-08),
}  # fmt: skip


def rows(d4, d13, d17):
    """Surfaces 1 to 19: radius, thickness, (index, Abbe number)."""
    return [
        (803.531, 1.0, (1.804, 46.5)),  # 1
        (9.701, 3.98, None),
        (15.152, 2.72, (1.85478, 24.8)),
        (26.245, d4, None),
        (127.703, 1.7, (1.6516, 58.5)),  # 5
        (-66.256, 4.27, None),
        (33.71, 3.14, (1.72, 42)),
        (-10.341, 1.01, (1.8061, 33.3)),
        (-62.644, 2.03, None),
        (INF, 4.41, None),  # 10: stop
        (23.914, 1.5, (1.83481, 42.7)),
        (10.631, 4.44, (1.497, 81.5)),
        (-21.854, d13, None),
        (13.78, 0.8, (1.85478, 24.8)),
        (10.678, 4.14, None),  # 15
        (-9.868, 2.0, (1.5311, 55.9)),
        (-13.822, d17, None),
        (-26.595, 2.0, (1.90366, 31.3)),
        (-19.72, 16.22, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12625353B2/example-6")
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
