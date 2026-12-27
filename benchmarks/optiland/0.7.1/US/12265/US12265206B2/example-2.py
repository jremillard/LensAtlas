"""US12265206B2/example-2: zoom lens, 10 elements, 4.92 to 22.64 mm, f/2.21 to 5.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d6, d17
    1: (4.92, 2.21, 40.3, 15.24, 0.48),
    2: (13.78, 3.85, None, 3.01, 7.88),
    3: (22.64, 5.5, None, 0.35, 15.28),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, -4.91818e-04, -1.64329e-05, -2.25232e-06, 1.37587e-08),
    9: (0.0, 7.93148e-05, 1.7723e-05, -4.22171e-06, 2.57401e-07),
}  # fmt: skip


def rows(d6, d17):
    """Surfaces 1 to 21: radius, thickness, (index, Abbe number)."""
    return [
        (-47.768, 1.63, (2.001, 29.1)),  # 1
        (-17.897, 0.6, (1.90525, 35)),
        (9.046, 2.08, None),
        (-150.026, 0.45, (1.497, 81.5)),
        (9.573, 2.09, (2.0509, 26.9)),  # 5
        (42.132, d6, None),
        (INF, 0.3, None),  # 7: stop
        (10.408, 1.7, (1.6935, 53.2)),
        (16.897, 0.15, None),
        (7.844, 3.78, (1.497, 81.5)),  # 10
        (-6.11, 0.28, None),
        (-9.386, 0.45, (1.95906, 17.5)),
        (-14.553, 1.69, None),
        (74.3, 3.18, (1.85025, 30.1)),
        (-19.106, 0.72, None),  # 15
        (-4.859, 0.45, (1.90366, 31.3)),
        (-29.6, d17, None),
        (34.035, 1.11, (1.92286, 18.9)),
        (-70.152, 0.9, None),
        (INF, 0.5, (1.52, 61.4)),  # 20
        (INF, 2.13, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12265206B2/example-2")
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
