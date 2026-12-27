"""US8908283B2/example-7: zoom lens, 12 elements, 18.5 to 53.4 mm, f/3.7 to 6.1. Optiland 0.7.1.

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
    1: (18.5, 3.7, 39.05, 32.3, 2.71, 16.54, 38.132566),
    2: (35.3, 5.3, None, 9.65, 8.06, 11.19, 55.356981),
    3: (53.4, 6.1, None, 2.18, 12.3, 6.96, 74.172569),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.0, 2.5968e-05, 5.3443e-08, -7.4059e-11, 7.6103e-13),
}  # fmt: skip


def rows(d7, d12, d16, d21):
    """Surfaces 1 to 21: radius, thickness, (index, Abbe number)."""
    return [
        (115.5513, 1.9, (1.5168, 64.1)),  # 1
        (15.6014, 0.17, (1.55389, 38.1)),
        (13.3, 10.0, None),
        (-248.6179, 1.5, (1.62299, 58.2)),
        (34.6127, 1.1, None),  # 5
        (29.6569, 3.1, (1.78472, 25.7)),
        (74.7181, d7, None),
        (53.9942, 0.9, (1.84666, 23.8)),
        (22.5667, 4.3, (1.51823, 58.9)),
        (-29.594, 0.1, None),  # 10
        (19.0339, 1.8, (1.51823, 58.9)),
        (47.287, d12, None),
        (INF, 2.9, None),  # 13: stop
        (-43.2107, 2.75, (2.14352, 17.8)),
        (-17.4145, 0.8, (2.0033, 28.3)),  # 15
        (198.6809, d16, None),
        (INF, 3.2, (1.51742, 52.3)),
        (-24.521, 0.1, None),
        (90.7179, 5.7, (1.497, 81.6)),
        (-16.63, 1.3, (1.85026, 32.4)),  # 20
        (-55.9527, d21, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8908283B2/example-7")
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
