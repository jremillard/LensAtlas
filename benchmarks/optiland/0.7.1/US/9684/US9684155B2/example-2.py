"""US9684155B2/example-2: zoom lens, 16 elements, 12.36 to 23.28 mm, f/4.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d12, d13, d31
    1: (12.36, 4.12, 60.26, 20.62, 9.4, 40.01),
    2: (17.82, 4.12, 50.52, 6.58, 6.6, 51.17),
    3: (23.28, 4.12, 42.9, 0.44, 3.8, 62.34),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 6.42646e-06, -8.86916e-09, 1.26766e-11, -9.48216e-15, 3.74162e-18, -2.77582e-22),
    4: (-1.00193, 9.47246e-06, -3.04033e-08, -9.25956e-11, 1.29892e-13, 0.0, 0.0),
    6: (0.0, 2.20599e-05, 2.45095e-08, 5.49604e-10, -3.00594e-12, 8.33695e-15, 0.0),
    31: (0.0, 2.69196e-05, 2.94334e-08, 8.62945e-10, -6.99775e-12, 3.65541e-14, 0.0),
}  # fmt: skip


def rows(d12, d13, d31):
    """Surfaces 1 to 31: radius, thickness, (index, Abbe number)."""
    return [
        (66.54, 2.6, (1.7725, 49.6)),  # 1
        (25.367, 8.07, None),
        (28.749, 2.6, (1.58383, 59.4)),
        (16.316, 10.33, None),
        (100.001, 2.1, (1.854, 40.4)),  # 5
        (32.421, 6.16, None),
        (189.979, 1.3, (1.59522, 67.7)),
        (39.134, 5.01, None),
        (-53.88, 1.2, (1.43875, 94.9)),
        (56.561, 0.15, None),  # 10
        (36.018, 7.45, (1.72047, 34.7)),
        (-99.582, d12, None),
        (INF, d13, None),
        (INF, 1.74, None),  # 14: stop
        (20.662, 1.0, (2.001, 29.1)),  # 15
        (15.022, 7.9, (1.6134, 44.3)),
        (-32.08, 1.45, None),
        (-26.143, 0.9, (1.91082, 35.3)),
        (26.601, 3.61, (1.85478, 24.8)),
        (-105.795, 3.69, None),  # 20
        (INF, 0.0, None),
        (29.922, 0.95, (1.883, 40.8)),
        (14.726, 6.0, (1.497, 81.5)),
        (-106.579, 0.14, None),
        (-86.482, 0.95, (1.76421, 50.4)),  # 25
        (81.303, 0.15, None),
        (21.584, 6.24, (1.497, 81.5)),
        (-28.319, 0.2, None),
        (-261.504, 1.05, (1.883, 40.8)),
        (19.182, 5.48, (1.58313, 59.4)),  # 30
        (-103.197, d31, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9684155B2/example-2")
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
