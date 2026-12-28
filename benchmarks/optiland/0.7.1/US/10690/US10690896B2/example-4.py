"""US10690896B2/example-4: zoom lens, 14 elements, 18.5 to 53.4 mm, f/3.62 to 5.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 18

POSITIONS = {  # focal length, F-number, half field, d8, d10, d12, d18, d21, d25
    1: (18.5, 3.62, 40.295, 37.04, 6.41, 3.03, 1.7, 8.27, 41.809655),
    2: (35.0, 4.6, None, 12.65, 7.23, 1.94, 5.44, 4.81, 57.962297),
    3: (53.4, 5.88, None, 3.4, 7.4, 1.78, 9.04, 1.2, 74.714523),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (-1.0, 7.02973e-06, 1.5375e-08, -2.66094e-11, 4.94903e-14),
    23: (-1.0, 2.52535e-05, 1.69828e-07, -4.24774e-09, 3.75173e-11),
}  # fmt: skip


def rows(d8, d10, d12, d18, d21, d25):
    """Surfaces 1 to 25: radius, thickness, (index, Abbe number)."""
    return [
        (209.27, 1.2, (1.58913, 61.22)),  # 1
        (80.0, 0.5, None),
        (95.02, 1.5, (1.58913, 61.22)),
        (20.08, 0.17, (1.56093, 36.64)),
        (17.11, 8.89, None),  # 5
        (88.5, 1.4, (1.62299, 58.12)),
        (20.9, 4.97, (1.84666, 23.8)),
        (39.72, d8, None),
        (91.28, 1.69, (1.48749, 70.31)),
        (-64.46, d10, None),  # 10
        (-31.66, 0.8, (1.7725, 49.62)),
        (-113.87, d12, None),
        (45.03, 2.87, (1.60311, 60.69)),
        (-44.31, 0.1, None),
        (28.29, 4.12, (1.48749, 70.31)),  # 15
        (-25.69, 0.8, (1.84666, 23.8)),
        (-63.83, 0.75, None),
        (INF, d18, None),  # 18: stop
        (-76.88, 2.44, (1.80518, 25.45)),
        (-14.69, 0.8, (1.7495, 35.25)),  # 20
        (39.81, d21, None),
        (87.75, 1.3, (1.52444, 56.21)),
        (100.0, 1.63, None),
        (-130.16, 2.1, (1.48749, 70.31)),
        (-24.08, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10690896B2/example-4")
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
