"""US11099365B2/embodiment-2: zoom lens, 17 elements, 24.72 to 166.47 mm, f/4.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d5, d11, d12, d22, d25, d27
    1: (24.72, 4.12, 37.29, 0.56, 46.48, 34.05, 2.74, 24.07, 0.49),
    2: (99.78, 4.12, 12.23, 32.07, 14.98, 2.41, 12.86, 41.26, 4.82),
    3: (166.47, 4.12, 7.4, 45.57, 1.48, 1.49, 16.64, 37.99, 5.24),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -4.14167e-07, 5.90722e-09, -3.70354e-12, 0.0),
    7: (0.761646, -5.73616e-06, -2.5081e-09, -2.37233e-12, 1.04964e-14),
    13: (-2.24431, 8.16203e-06, -2.06412e-09, 6.13154e-12, 0.0),
    14: (215087000.0, 3.88144e-06, -9.79489e-10, 4.97163e-12, -2.56355e-15),
}  # fmt: skip


def rows(d5, d11, d12, d22, d25, d27):
    """Surfaces 1 to 32: radius, thickness, (index, Abbe number)."""
    return [
        (276.814, 2.52, (1.91082, 35.3)),  # 1
        (62.102, 11.07, (1.59522, 67.7)),
        (-765.084, 0.2, None),
        (65.832, 6.95, (1.7725, 49.6)),
        (601.398, d5, None),  # 5
        (745.229, 1.61, (1.88202, 37.2)),
        (28.425, 12.46, None),
        (-37.137, 1.2, (1.6968, 55.5)),
        (119.599, 2.72, None),
        (116.477, 3.2, (2.00272, 19.3)),  # 10
        (-155.767, d11, None),
        (INF, d12, None),  # 12: stop
        (30.634, 10.17, (1.58313, 59.4)),
        (INF, 0.43, None),
        (109.37, 2.48, (1.59522, 67.7)),  # 15
        (34.12, 5.12, None),
        (44.243, 1.66, (1.85478, 24.8)),
        (25.908, 9.85, (1.497, 81.5)),
        (-60.926, 0.58, None),
        (53.513, 1.91, (1.85478, 24.8)),  # 20
        (32.69, 5.42, (1.6935, 53.2)),
        (-920.851, d22, None),
        (-182.869, 3.27, (1.95906, 17.5)),
        (-42.349, 1.15, (1.83481, 42.7)),
        (38.429, d25, None),  # 25
        (80.892, 9.97, (1.51823, 58.9)),
        (-49.368, d27, None),
        (121.097, 8.94, (1.48749, 70.2)),
        (-38.242, 1.44, (2.001, 29.1)),
        (323.181, 18.68, None),  # 30
        (INF, 5.0, (1.51633, 64.1)),
        (INF, 2.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11099365B2/embodiment-2")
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
    # From surface 30, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[29:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
