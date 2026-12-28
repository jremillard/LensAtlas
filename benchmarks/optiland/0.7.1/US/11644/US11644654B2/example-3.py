"""US11644654B2/example-3: zoom lens, 17 elements, 10 to 17.46 mm, f/4.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d12, d13, d30
    1: (10.0, 4.12, 65.19, 28.13, 0.6, 14.19),
    2: (15.0, 4.12, 55.27, 5.98, 4.64, 21.45),
    3: (17.46, 4.12, 51.1, 1.95, 3.56, 25.02),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.631584, -1.31185e-06, -1.75654e-08, 4.57968e-11, -1.01078e-13, 9.23023e-17, -3.08376e-20),
    5: (0.0, -1.10225e-05, 1.66949e-08, -1.1421e-10, 3.213e-13, -4.00887e-16, 1.82668e-19),
    28: (0.0, 2.88197e-05, 7.61765e-08, -5.1102e-10, -3.27489e-12, 3.11603e-14, -1.19975e-16),
}  # fmt: skip


def rows(d12, d13, d30):
    """Surfaces 1 to 30: radius, thickness, (index, Abbe number)."""
    return [
        (48.757, 2.9, (1.804, 46.6)),  # 1
        (21.728, 9.56, None),
        (58.586, 2.3, (1.497, 81.5)),
        (26.194, 8.01, None),
        (43.199, 2.1, (2.00069, 25.5)),  # 5
        (20.025, 6.81, None),
        (101.582, 1.3, (2.0509, 26.9)),
        (50.077, 4.36, None),
        (-62.903, 1.15, (1.59522, 67.7)),
        (78.309, 0.15, None),  # 10
        (41.742, 6.07, (1.85478, 24.8)),
        (-76.743, d12, None),
        (INF, d13, None),  # 13: stop
        (32.12, 0.65, (1.95906, 17.5)),
        (11.507, 4.35, (1.85025, 30.1)),  # 15
        (-521.297, 0.72, None),
        (-31.863, 0.65, (1.883, 40.8)),
        (16.11, 5.3, (1.92286, 20.9)),
        (-56.286, 2.65, None),
        (15.555, 0.95, (2.0509, 26.9)),  # 20
        (12.417, 7.4, (1.497, 81.5)),
        (-68.881, 0.15, None),
        (18.72, 0.95, (2.0509, 26.9)),
        (10.177, 11.14, (1.497, 81.5)),
        (-23.164, 0.98, None),  # 25
        (-20.472, 1.2, (1.90043, 37.4)),
        (20.45, 7.71, (1.497, 81.5)),
        (-51.355, 0.77, None),
        (66.644, 2.3, (1.89286, 20.4)),
        (186.394, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11644654B2/example-3")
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
