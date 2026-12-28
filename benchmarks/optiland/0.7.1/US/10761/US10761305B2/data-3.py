"""US10761305B2/data-3: zoom lens, 13 elements, 9.06 to 42.5 mm, f/1.85 to 2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d3, d11, d12, d17, d19, d21, d23, d25
    1: (9.06, 1.85, 35.52, 0.29, 12.41, 5.57, 5.49, 0.89, 0.96, 4.3, 3.05),
    2: (15.52, 2.5, 26.25, -0.11, 5.76, 3.38, 3.61, 0.4, 1.41, 9.14, 6.06),
    3: (42.5, 2.88, 10.52, 16.51, 0.69, 1.19, 2.85, 1.83, 2.76, 11.78, 7.33),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, 3.67272e-06, 3.21767e-07, -6.27558e-09, 1.44654e-10),
    13: (0.0, -5.64138e-05, -1.36603e-07, 0.0, 0.0),
    14: (0.0, 3.91437e-05, -1.55738e-07, 7.92017e-10, 2.40964e-12),
    24: (0.0, -7.53019e-06, 2.38999e-07, -6.38981e-10, 1.07827e-14),
}  # fmt: skip


def rows(d3, d11, d12, d17, d19, d21, d23, d25):
    """Surfaces 1 to 25: radius, thickness, (index, Abbe number)."""
    return [
        (29.988, 0.8, (1.94595, 18)),  # 1
        (22.821, 3.51, (1.8042, 46.5)),
        (129.055, d3, None),
        (66.53, 0.7, (1.88202, 37.2)),
        (10.469, 4.54, None),  # 5
        (-45.781, 0.4, (1.88202, 37.2)),
        (43.487, 0.1, None),
        (25.818, 1.74, (1.95906, 17.5)),
        (-78.185, 1.02, None),
        (-17.234, 0.4, (1.7725, 49.6)),  # 10
        (-80.35, d11, None),
        (INF, d12, None),  # 12: stop
        (13.672, 3.83, (1.78086, 48.3)),
        (-34.303, 0.1, None),
        (12.002, 3.46, (1.49695, 81.6)),  # 15
        (-124.118, 0.4, (1.85478, 24.8)),
        (9.243, d17, None),
        (33.948, 2.07, (1.497, 81.5)),
        (-26.472, d19, None),
        (14.272, 2.89, (1.63694, 35.9)),  # 20
        (-33.629, d21, None),
        (-20.39, 0.4, (1.88236, 37.2)),
        (15.357, d23, None),
        (25.056, 2.2, (1.85135, 40.1)),
        (290.032, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10761305B2/data-3")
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
