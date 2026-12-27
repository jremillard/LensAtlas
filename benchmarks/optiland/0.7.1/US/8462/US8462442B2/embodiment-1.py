"""US8462442B2/embodiment-1: zoom lens, 8 elements, 5.143 to 24.269 mm, f/3.29 to 5.65. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8

POSITIONS = {  # focal length, F-number, half field, d3, d7, d13, d15, d17
    1: (5.1431, 3.29015, 39.7157, 0.5, 14.3643, 1.95, 5.4231, 0.506064),
    2: (11.1843, 4.01644, None, 7.4045, 5.4342, 5.084, 5.862, 0.489956),
    3: (24.2692, 5.64694, None, 13.6271, 1.45, 13.7078, 2.4927, 0.491864),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 9.4658e-06, 9.24959e-08, -1.94161e-09, 1.28468e-11),
    4: (0.0, 1.90757e-04, -2.48139e-06, 2.09358e-08, -1.46592e-10),
    5: (-3.89389, 2.6095e-03, -6.64984e-05, 1.90753e-06, -2.68626e-08),
    9: (-0.322756, -2.20274e-04, 5.00961e-06, -3.55501e-07, 2.49143e-07),
    14: (0.0, -1.11027e-04, 2.59208e-05, -1.40393e-06, 3.02037e-08),
}  # fmt: skip


def rows(d3, d7, d13, d15, d17):
    """Surfaces 1 to 17: radius, thickness, (index, Abbe number)."""
    return [
        (53.88697, 0.7, (2.14422, 17.5)),  # 1
        (33.61269, 2.7, (1.883, 40.8)),
        (-78.62344, d3, None),
        (-29.6144, 0.9, (1.85976, 40.6)),
        (5.38671, 0.9697, None),  # 5
        (7.60867, 1.7, (2.0017, 20.6)),
        (17.83321, d7, None),
        (INF, 0.0, None),  # 8: stop
        (4.83218, 2.5, (1.85976, 40.6)),
        (-20.78204, 0.4, (1.84666, 23.8)),  # 10
        (4.18088, 0.6, None),
        (23.22285, 1.7, (1.883, 40.8)),
        (-15.2763, d13, None),
        (-136.7389, 1.8, (1.8042, 46.5)),
        (-15.1735, d15, None),  # 15
        (INF, 1.0, (1.5168, 64.2)),
        (INF, d17, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8462442B2/embodiment-1")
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
