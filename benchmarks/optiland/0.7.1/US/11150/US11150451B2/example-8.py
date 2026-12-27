"""US11150451B2/example-8: zoom lens, 12 elements, 51.5 to 242.5 mm, f/4.49 to 6.35. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d3, d8, d16, d20, d22
    1: (51.5, 4.49, 16.5, 3.189, 52.75, 12.22, 5.964, 15.98855),
    2: (147.0, 5.23, None, 50.971, 16.964, 8.654, 18.848, 16.006805),
    3: (242.5, 6.35, None, 61.368, 2.613, 2.561, 40.545, 16.055481),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, -6.04393e-06, -5.13093e-09, -1.58013e-11),
}  # fmt: skip


def rows(d3, d8, d16, d20, d22):
    """Surfaces 1 to 22: radius, thickness, (index, Abbe number)."""
    return [
        (66.20579, 2.0, (1.8919, 37.1)),  # 1
        (46.51466, 9.965, (1.49782, 82.6)),
        (-253.04363, d3, None),
        (-113.59911, 1.5, (1.618, 63.3)),
        (96.53848, 1.543, None),  # 5
        (-75.73354, 1.5, (1.58913, 61.2)),
        (42.43845, 2.891, (1.84666, 23.8)),
        (109.64148, d8, None),
        (INF, 1.0, None),  # 9: stop
        (23.81391, 4.594, (1.61881, 63.9)),  # 10
        (-192.35661, 11.074, None),
        (-109.3216, 1.5, (1.95375, 32.3)),
        (18.85959, 3.991, (1.49782, 82.6)),
        (-49.11786, 10.482, None),
        (42.16349, 3.131, (1.69895, 30.1)),  # 15
        (-192.85659, d16, None),
        (-58.0091, 3.101, (1.62004, 36.4)),
        (-24.00528, 3.399, None),
        (-20.05219, 1.5, (1.618, 63.3)),
        (56.15912, d20, None),  # 20
        (-99.07327, 3.231, (1.48749, 70.3)),
        (-69.36557, d22, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11150451B2/example-8")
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
