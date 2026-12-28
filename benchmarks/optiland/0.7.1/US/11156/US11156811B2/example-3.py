"""US11156811B2/example-3: zoom lens, 20 elements, 24.72 to 270 mm, f/4.12 to 6.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d5, d12, d23, d28, d31, d34
    1: (24.72, 4.12, 37.25, 1.05, 27.43, 12.25, 7.38, 14.36, 12.42),
    2: (85.0, 5.66, 14.28, 40.47, 11.4, 4.41, 5.86, 15.88, 44.64),
    3: (270.0, 6.4, 4.58, 80.95, 2.92, 1.89, 1.5, 20.25, 65.4),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    24: (0.0, -6.42961e-06, -3.43999e-09, -1.14491e-10, 1.66468e-12, -2.03424e-14),
    25: (0.0, 2.17161e-05, -4.0728e-09, -7.0545e-11, 1.39799e-12, -1.84311e-14),
}  # fmt: skip


def rows(d5, d12, d23, d28, d31, d34):
    """Surfaces 1 to 34: radius, thickness, (index, Abbe number)."""
    return [
        (169.716, 2.0, (1.90366, 31.3)),  # 1
        (92.911, 7.62, (1.497, 81.5)),
        (-407.317, 0.15, None),
        (76.967, 5.97, (1.48749, 70.2)),
        (412.709, d5, None),  # 5
        (240.416, 1.51, (2.001, 29.1)),
        (24.676, 5.15, None),
        (-68.764, 1.4, (1.60311, 60.6)),
        (26.617, 5.27, (1.92286, 20.9)),
        (-223.591, 1.78, None),  # 10
        (-35.544, 1.13, (1.76385, 48.5)),
        (-161.627, d12, None),
        (INF, 0.4, None),  # 13: stop
        (31.089, 3.37, (1.71736, 29.5)),
        (-196.005, 0.2, None),  # 15
        (24.797, 3.84, (1.59551, 39.2)),
        (-231.768, 0.95, (2.001, 29.1)),
        (25.526, 1.68, None),
        (43.467, 0.9, (2.00069, 25.5)),
        (20.795, 4.29, (1.762, 40.1)),  # 20
        (-81.875, 1.84, None),
        (-29.622, 1.05, (2.001, 29.1)),
        (-105.619, d23, None),
        (45.337, 4.43, (1.58313, 59.4)),
        (-46.205, 0.2, None),  # 25
        (-139.129, 1.23, (1.85478, 24.8)),
        (286.814, 5.7, (1.497, 81.5)),
        (-24.254, d28, None),
        (-599.361, 3.41, (1.84666, 23.8)),
        (-73.676, 1.0, (1.54814, 45.8)),  # 30
        (28.45, d31, None),
        (-55.05, 1.5, (1.7725, 49.6)),
        (1340.571, 3.66, (1.89286, 20.4)),
        (-108.676, d34, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11156811B2/example-3")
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
