"""US10416421B2/data-6: zoom lens, 19 elements, 18.52 to 130.96 mm, f/3.65 to 5.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d13, d25, d27, d34
    1: (18.52, 3.65, 36.41, 0.88, 17.43, 4.6, 1.65, 12.62),
    2: (48.85, 4.92, 15.62, 16.03, 5.94, 2.88, 3.36, 27.62),
    3: (130.96, 5.88, 5.95, 32.92, 1.0, 5.05, 1.2, 40.18),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 1.5195e-05, -7.93371e-09, -2.15457e-11, 1.53632e-12),
    22: (0.0, 1.73868e-05, -1.121e-07, -1.45283e-09, 1.132796e-11),
    26: (0.0, -2.4322e-05, 1.79012e-08, -9.65365e-09, -3.75584e-11),
    27: (0.0, 2.11717e-05, -1.85645e-08, -1.07067e-08, -2.36482e-11),
}  # fmt: skip


def rows(d5, d13, d25, d27, d34):
    """Surfaces 1 to 34: radius, thickness, (index, Abbe number)."""
    return [
        (80.919, 1.5, (1.95375, 32.3)),  # 1
        (39.536, 6.19, (1.497, 81.5)),
        (-4371.474, 0.15, None),
        (40.946, 5.23, (1.6968, 55.5)),
        (415.882, d5, None),  # 5
        (97.524, 1.4, (1.8322, 40.1)),
        (11.67, 4.88, None),
        (-20.888, 1.0, (1.8515, 40.8)),
        (51.468, 0.15, None),
        (30.48, 4.07, (1.89286, 20.4)),  # 10
        (-27.298, 1.75, None),
        (-14.088, 0.9, (2.001, 29.1)),
        (-22.558, d13, None),
        (INF, 1.45, None),  # 14: stop
        (24.541, 2.34, (1.7859, 44.2)),  # 15
        (-462.815, 0.15, None),
        (21.055, 3.27, (1.56732, 42.8)),
        (-29.997, 1.69, (1.83481, 42.7)),
        (27.468, 1.2, None),
        (19.11, 1.0, (1.762, 40.1)),  # 20
        (10.039, 4.17, (1.58313, 59.4)),
        (-57.56, 1.2, None),
        (-69.447, 1.0, (1.6727, 32.1)),
        (12.421, 3.05, (1.51633, 64.1)),
        (-45.048, d25, None),  # 25
        (16.484, 3.18, (1.4971, 81.6)),
        (-89.85, d27, None),
        (85.274, 0.7, (1.734, 51.5)),
        (14.726, 2.75, None),
        (-27.473, 6.1, (1.5927, 35.3)),  # 30
        (-10.788, 0.8, (1.7725, 49.6)),
        (-54.923, 1.15, None),
        (35.645, 3.98, (1.5927, 35.3)),
        (-178.719, d34, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10416421B2/data-6")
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
