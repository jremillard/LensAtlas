"""US12265206B2/example-3: zoom lens, 10 elements, 4.92 to 21.13 mm, f/2.07 to 4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d6, d19
    1: (4.92, 2.07, 44.4, 13.78, 0.77),
    2: (13.03, 3.29, None, 2.89, 7.5),
    3: (21.13, 4.5, None, 0.35, 14.23),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.44424e-04, 1.67835e-06, -3.23823e-08, 2.05884e-09),
    8: (0.0, -4.09901e-04, -1.49287e-05, -1.67695e-06, 8.48762e-09),
    9: (0.0, 7.93148e-05, 2.4494e-06, -2.77573e-06, 8.95995e-08),
}  # fmt: skip


def rows(d6, d19):
    """Surfaces 1 to 21: radius, thickness, (index, Abbe number)."""
    return [
        (95.927, 0.6, (2.0509, 26.9)),  # 1
        (11.639, 1.33, (1.6935, 53.2)),
        (16.486, 3.02, None),
        (-10.843, 0.45, (1.497, 81.5)),
        (12.934, 1.44, (1.95906, 17.5)),  # 5
        (49.257, d6, None),
        (INF, 0.3, None),  # 7: stop
        (9.347, 1.7, (1.58313, 59.4)),
        (23.866, 0.15, None),
        (8.315, 3.74, (1.497, 81.5)),  # 10
        (-8.261, 0.36, None),
        (-21.277, 0.45, (1.95906, 17.5)),
        (119.493, 2.01, None),
        (16.345, 2.62, (1.8, 29.8)),
        (-48.763, 0.91, None),  # 15
        (-5.188, 0.45, (1.90366, 31.3)),
        (-10.584, 0.4, None),
        (17.591, 1.32, (1.95906, 17.5)),
        (19.063, d19, None),
        (INF, 0.5, (1.52, 61.4)),  # 20
        (INF, 2.7, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12265206B2/example-3")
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
