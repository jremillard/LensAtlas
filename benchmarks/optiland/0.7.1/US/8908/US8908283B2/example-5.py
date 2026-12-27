"""US8908283B2/example-5: zoom lens, 12 elements, 18.5 to 53.4 mm, f/3.8 to 6.2. Optiland 0.7.1.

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
    1: (18.5, 3.8, 39.25, 32.3, 2.71, 16.54, 38.132532),
    2: (35.3, 5.3, None, 9.65, 8.06, 11.19, 55.126298),
    3: (53.4, 6.2, None, 2.18, 12.3, 6.96, 73.730631),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.0, 2.6205e-05, 5.9408e-08, -4.881e-11, 7.6103e-13),
}  # fmt: skip


def rows(d7, d12, d16, d21):
    """Surfaces 1 to 21: radius, thickness, (index, Abbe number)."""
    return [
        (115.5513, 1.9, (1.5168, 64.1)),  # 1
        (15.6014, 0.17, (1.55389, 38.1)),
        (13.3, 10.0, None),
        (-203.6563, 1.5, (1.62299, 58.2)),
        (35.4686, 1.1, None),  # 5
        (29.5562, 3.1, (1.78472, 25.7)),
        (74.7181, d7, None),
        (59.7272, 0.9, (1.84666, 23.8)),
        (23.3566, 4.3, (1.51823, 58.9)),
        (-28.6402, 0.1, None),  # 10
        (19.3966, 1.8, (1.51823, 58.9)),
        (52.8204, d12, None),
        (INF, 2.9, None),  # 13: stop
        (-43.5025, 2.75, (1.94595, 18)),
        (-17.9969, 0.8, (1.85, 32.4)),  # 15
        (111.8314, d16, None),
        (INF, 3.2, (1.51742, 52.3)),
        (-23.6843, 0.1, None),
        (100.1845, 5.7, (1.497, 81.6)),
        (-16.586, 1.3, (1.85026, 32.4)),  # 20
        (-55.6622, d21, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8908283B2/example-5")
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
