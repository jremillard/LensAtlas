"""US12360349B2/example-1: zoom lens, 14 elements, 9.27 to 17.46 mm, f/4.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d10, d16, d22, d24
    1: (9.27, 4.12, 63.98, 20.01, 2.69, 3.08, 15.71),
    2: (13.03, 4.12, 56.92, 8.87, 2.84, 4.43, 19.67),
    3: (17.46, 4.12, 51.1, 1.45, 2.59, 6.79, 23.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 1.33902e-05, 2.91057e-08, -1.28735e-10, 2.51334e-13, -2.33449e-16, 9.78493e-20),
    2: (-2.18793, 1.80881e-05, 7.96064e-08, 1.06798e-10, -1.71074e-12, 5.08897e-15, -4.61662e-18),
    23: (0.0, -5.76115e-05, 1.78402e-08, -1.18082e-09, -3.50838e-12, 8.05514e-14, 0.0),
}  # fmt: skip


def rows(d10, d16, d22, d24):
    """Surfaces 1 to 24: radius, thickness, (index, Abbe number)."""
    return [
        (72.063, 2.9, (1.804, 46.6)),  # 1
        (26.089, 5.22, None),
        (30.802, 1.4, (2.001, 29.1)),
        (15.833, 7.94, None),
        (74.154, 1.3, (1.72916, 54.7)),  # 5
        (17.697, 5.96, None),
        (-50.904, 1.3, (1.497, 81.5)),
        (19.613, 0.2, None),
        (19.629, 6.63, (1.64769, 33.8)),
        (-52.032, d10, None),  # 10
        (INF, 1.27, None),  # 11: stop
        (15.207, 1.0, (1.98612, 16.5)),
        (11.273, 6.7, (1.51742, 52.4)),
        (-17.526, 1.0, (1.90043, 37.4)),
        (16.259, 4.01, (1.8081, 22.8)),  # 15
        (-35.635, d16, None),
        (14.359, 1.2, (2.0509, 26.9)),
        (10.914, 7.82, (1.497, 81.5)),
        (-56.745, 0.15, None),
        (20.172, 1.2, (1.95375, 32.3)),  # 20
        (10.293, 8.27, (1.43875, 94.7)),
        (216.278, d22, None),
        (-44.874, 1.5, (2.001, 29.1)),
        (-241.108, d24, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12360349B2/example-1")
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
