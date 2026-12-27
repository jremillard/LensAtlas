"""US12399352B2/example-5: zoom lens, 14 elements, 18.5 to 58.92 mm, f/4.12 to 6.48. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d3, d11, d20, d22, d24, d26
    1: (18.5, 4.12, 49.09, 0.52, 35.49, 3.04, 4.99, 2.4, 24.47),
    2: (35.02, 5.39, None, 11.91, 13.46, 2.21, 5.82, 20.7, 23.18),
    3: (58.92, 6.48, None, 26.34, 1.34, 0.6, 7.42, 26.66, 37.26),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    23: (0.0, 7.20389e-06, 6.1251e-07, -8.74905e-09, 4.44564e-11),
    24: (0.0, 1.20516e-05, 3.59941e-07, -4.10774e-09, 1.22521e-11),
}  # fmt: skip


def rows(d3, d11, d20, d22, d24, d26):
    """Surfaces 1 to 26: radius, thickness, (index, Abbe number)."""
    return [
        (62.063, 1.5, (1.7783, 23.9)),  # 1
        (56.087, 5.67, (1.72916, 54.7)),
        (207.626, d3, None),
        (166.987, 1.5, (1.8707, 40.7)),
        (19.406, 6.48, None),  # 5
        (93.194, 1.3, (1.755, 52.3)),
        (24.593, 7.15, None),
        (-38.893, 1.2, (1.497, 81.6)),
        (72.839, 0.25, None),
        (44.017, 6.04, (1.8919, 37.1)),  # 10
        (-67.133, d11, None),
        (-479.567, 2.43, (1.59282, 68.6)),
        (-50.771, 2.66, None),
        (INF, 0.9, None),  # 14: stop
        (26.572, 4.02, (1.55032, 75.5)),  # 15
        (-18.947, 1.0, (1.755, 52.3)),
        (-104.111, 5.33, None),
        (34.297, 1.0, (1.8707, 40.7)),
        (13.696, 4.83, (1.5941, 60.5)),
        (-45.111, d20, None),  # 20
        (41.785, 1.2, (1.8707, 40.7)),
        (17.825, d22, None),
        (-51.718, 2.5, (1.5311, 55.9)),
        (-44.013, d24, None),
        (-48.971, 4.14, (1.51742, 52.2)),  # 25
        (-30.063, d26, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12399352B2/example-5")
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
