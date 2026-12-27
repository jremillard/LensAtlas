"""US8004772B2/table-38: zoom lens, 6 elements, 4.52 to 25.497 mm, f/2.92 to 7.49. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d4, d11, d13, d15
    1: (4.5204, 2.92132, 41.3621, 14.3758, 2.2899, 4.5197, 0.904646),
    2: (11.0121, 5.03801, None, 4.8086, 11.5361, 2.2129, 0.881094),
    3: (25.4968, 7.49395, None, 0.2, 25.6839, 1.6481, 0.858735),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 1.92866e-06, -2.59806e-07, 0.0, 0.0, 0.0, 0.0),
    2: (-1.12457, 9.6524e-04, 7.72275e-06, -3.45452e-06, 2.84301e-07, -9.70703e-09, 1.17484e-10),
    3: (0.0, 2.90216e-04, 7.3056e-06, -2.22065e-06, 1.70191e-07, -5.52242e-09, 6.43532e-11),
    5: (-0.232994, -3.3763e-04, 2.7987e-06, -3.71831e-06, 3.04308e-07, 0.0, 0.0),
    12: (0.0, -3.9827e-04, 1.52053e-05, -8.64592e-07, 2.48416e-07, -4.83203e-09, 0.0),
    13: (0.0, 1.48124e-04, -1.28334e-05, 2.23453e-06, 2.99201e-08, 1.47871e-09, 0.0),
}  # fmt: skip


def rows(d4, d11, d13, d15):
    """Surfaces 1 to 15: radius, thickness, (index, Abbe number)."""
    return [
        (65.268, 1.06, (1.8528, 39)),  # 1
        (5.431, 1.504, None),
        (8.758, 1.75, (1.99537, 20.7)),
        (14.381, d4, None),
        (4.348, 2.5, (1.80359, 40.8)),  # 5
        (154.36, 0.0, None),
        (154.36, 0.4, (1.80518, 25.5)),
        (3.786, 0.477, None),
        (12.801, 1.144, (1.7725, 49.6)),
        (-16.773, 0.3, None),  # 10
        (INF, d11, None),  # 11: stop
        (-21.934, 1.334, (1.60602, 57.4)),
        (-8.75, d13, None),
        (INF, 0.78, (1.5168, 64.2)),
        (INF, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8004772B2/table-38")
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
