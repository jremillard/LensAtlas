"""US12265206B2/example-5: zoom lens, 11 elements, 4.5 to 21.6 mm, f/2.08 to 5.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d8, d19
    1: (4.5, 2.08, 50.6, 13.41, 0.4),
    2: (13.05, 3.64, None, 2.6, 8.63),
    3: (21.6, 5.2, None, 0.35, 16.87),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.47374e-04, 1.22538e-06, 1.34899e-08, 1.33362e-09),
    10: (0.0, -5.04208e-04, -2.50613e-05, -1.39196e-06, 4.35507e-10),
    11: (0.0, 7.93148e-05, -1.26384e-05, -1.89698e-06, 7.97661e-08),
}  # fmt: skip


def rows(d8, d19):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (-701.401, 1.2, (2.0509, 26.9)),  # 1
        (-76.233, 0.6, (1.58313, 59.4)),
        (13.85, 1.8, None),
        (INF, 0.7, (1.6968, 55.5)),
        (29.466, 1.68, None),  # 5
        (-16.719, 0.45, (1.6516, 58.5)),
        (11.132, 1.87, (2.0509, 26.9)),
        (49.984, d8, None),
        (INF, 0.5, None),  # 9: stop
        (9.3, 1.7, (1.6935, 53.2)),  # 10
        (21.612, 0.15, None),
        (7.398, 3.37, (1.497, 81.5)),
        (-8.308, 0.15, None),
        (67.261, 0.45, (1.89286, 20.4)),
        (7.601, 1.05, None),  # 15
        (8.027, 3.37, (1.738, 32.3)),
        (-165.697, 1.03, None),
        (-4.433, 0.45, (1.60311, 60.6)),
        (-16.535, d19, None),
        (26.723, 1.16, (1.90366, 31.3)),  # 20
        (-54.872, 0.9, None),
        (INF, 0.5, (1.52, 61.4)),
        (INF, 2.12, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12265206B2/example-5")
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
