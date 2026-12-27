"""US8184377B2/embodiment-1: compact camera zoom at four positions. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
D = 0.5875618

POSITIONS = {  # focal length, F-number, half field, d5, d11, d12, d18, d20, d22
    1: (5.15, 2.87, 37.9, 0.78, 31.79, 10.87, 2.59, 5.68, 9.15),
    2: (8.68, 3.56, 24.9, 6.37, 22.02, 4.78, 4.26, 6.01, 11.5),
    3: (26.98, 4.75, 8.16, 31.22, 10.64, 1.08, 6.26, 4.38, 19.92),
    4: (137.95, 5.76, 1.6, 57.27, 2.46, 0.8, 8.71, 18.2, 9.7),
}

ASPHERES = {  # K, A4, A6, A8
    13: (0.551145, -1.38948e-04, -8.42963e-07, -1.89369e-08),
    14: (-10.0023, 4.54336e-05, 0, 0),
}


def rows(d5, d11, d12, d18, d20, d22):
    """(radius, thickness, (index, Abbe number) or None) for surfaces 1 to 24."""
    return [
        (121.799, 1.6, (1.8061, 33.3)),
        (49.556, 4.62, (1.497, 81.5)),
        (-194.668, 0.18, None),
        (42.248, 3.0, (1.60311, 60.6)),
        (133.383, d5, None),
        (84.974, 1.0, (1.883, 40.8)),
        (8.369, 4.26, None),
        (-24.608, 0.7, (1.7725, 49.6)),
        (58.741, 0.22, None),
        (18.926, 2.07, (1.94595, 18.0)),
        (102.403, d11, None),
        (INF, d12, None),
        (10.353, 2.8, (1.58313, 59.4)),
        (-109.462, 2.9, None),
        (23.498, 0.7, (1.84666, 23.9)),
        (9.54, 0.66, None),
        (18.598, 1.97, (1.48749, 70.2)),
        (-25.104, d18, None),
        (782.644, 0.7, (1.48749, 70.2)),
        (24.65, d20, None),
        (17.657, 1.65, (1.48749, 70.2)),
        (-1178.697, d22, None),
        (INF, 0.8, (1.51633, 64.1)),
        (INF, 0.5, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0):
    lens = Optic("US8184377B2/embodiment-1")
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
            is_stop=i == 12,
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    if angle:
        lens.fields.add(y=angle)
    lens.wavelengths.add(D, is_primary=True)
    return lens


out = {}
for number, (focal, f_number, angle, *spaces) in POSITIONS.items():
    lens = build(rows(*spaces), focal / f_number, angle if number == 1 else 0.0)
    out[f"f_{number}"] = value(lens.paraxial.f2())
    # Cut after surface 22, the last one with power: the back focus in air.
    front = build(rows(*spaces)[:22], focal / f_number)
    y, u = front.paraxial.marginal_ray()
    out[f"bf_{number}"] = -value(y[-2]) / value(u[-2])
    if number == 1:
        lens.ray_tracer.set_aiming("robust")
        out["ih_1"] = abs(value(lens.trace_generic(0, 1, 0, 0, D).y))
print(json.dumps(out))
