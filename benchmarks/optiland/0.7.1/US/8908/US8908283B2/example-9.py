"""US8908283B2/example-9: zoom lens, 12 elements, 18.5 to 53.4 mm, f/3.7 to 5.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d7, d12, d16, d21
    1: (18.5, 3.7, 39.0, 33.78, 2.43, 16.35, 38.516392),
    2: (35.2, 5.0, None, 11.13, 7.79, 10.99, 54.605575),
    3: (53.4, 5.9, None, 3.66, 12.02, 6.76, 72.672049),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.0, 2.4722e-05, 7.9219e-08, -1.4112e-10, 8.5922e-13),
}  # fmt: skip


def rows(d7, d12, d16, d21):
    """Surfaces 1 to 21: radius, thickness, (index, Abbe number)."""
    return [
        (120.5277, 1.9, (1.5168, 64.1)),  # 1
        (15.4284, 0.17, (1.55389, 38.1)),
        (13.345, 10.0, None),
        (-203.2133, 1.5, (1.62299, 58.2)),
        (70.4202, 1.1, None),  # 5
        (27.2078, 3.1, (2.14352, 17.8)),
        (33.038, d7, None),
        (34.2985, 0.9, (1.84666, 23.8)),
        (17.981, 4.2, (1.51823, 58.9)),
        (-30.6254, 0.1, None),  # 10
        (19.4154, 1.9, (1.51823, 58.9)),
        (38.9724, d12, None),
        (INF, 2.9, None),  # 13: stop
        (-37.8261, 2.75, (1.85026, 32.4)),
        (-10.7739, 0.8, (1.804, 46.6)),  # 15
        (86.6088, d16, None),
        (INF, 3.2, (1.51823, 58.9)),
        (-25.3312, 0.1, None),
        (140.4429, 5.2, (1.48749, 70.5)),
        (-16.6752, 1.3, (1.85026, 32.4)),  # 20
        (-40.5396, d21, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8908283B2/example-9")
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
