"""US8514496B2/table-9: zoom lens, 14 elements, 18.6 to 131.33 mm, f/3.6 to 5.78. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d5, d14, d21, d26
    1: (18.6, 3.6, 38.46, 2.372, 19.0, 7.454, 37.374446),
    2: (70.11, 5.16, 11.14, 32.527, 6.648, 2.491, 60.519224),
    3: (131.33, 5.78, 6.03, 43.211, 1.94, 2.0, 69.72787),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 3.139e-05, -1.027e-07, 3.042e-10, -3.046e-13),
    26: (0.0, 5.093e-05, 1.846e-07, 5.705e-10, 0.0),
}  # fmt: skip


def rows(d5, d14, d21, d26):
    """Surfaces 1 to 26: radius, thickness, (index, Abbe number)."""
    return [
        (135.134, 1.8, (1.84666, 23.8)),  # 1
        (60.679, 7.825, (1.5168, 64.2)),
        (-424.986, 0.173, None),
        (49.779, 5.037, (1.7725, 49.6)),
        (145.81, d5, None),  # 5
        (731.924, 0.2, (1.52972, 42.7)),
        (154.345, 1.25, (1.83481, 42.7)),
        (12.411, 5.501, None),
        (-37.96, 1.226, (1.83481, 42.7)),
        (49.0, 0.5, None),  # 10
        (29.3, 3.681, (1.84666, 23.8)),
        (-29.3, 0.692, None),
        (-19.578, 1.25, (1.7725, 49.6)),
        (-114.254, d14, None),
        (INF, 0.7, None),  # 15: stop
        (57.277, 2.29, (1.48749, 70.4)),
        (-57.277, 0.5, None),
        (25.498, 3.367, (1.48749, 70.4)),
        (-104.456, 0.549, None),
        (-39.128, 1.3, (1.70154, 41.2)),  # 20
        (258.781, d21, None),
        (19.875, 5.396, (1.497, 81.6)),
        (-43.551, 2.009, None),
        (-143.308, 1.5, (1.8044, 39.6)),
        (15.843, 5.0, (1.58913, 61.2)),  # 25
        (-139.484, d26, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8514496B2/table-9")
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
