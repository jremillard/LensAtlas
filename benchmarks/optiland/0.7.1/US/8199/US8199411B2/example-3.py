"""US8199411B2/example-3: 15-element zoom lens at three positions. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
D = 0.5875618

POSITIONS = [  # focal length, F-number, half field, d8, d13, d20, d27
    (17.51, 4.1, 52, 22.26, 1, 14.53, 41.984388),
    (24, 4.1, 52, 11.66, 5.59, 9.95, 49.149638),
    (38.8, 4.1, 26, 1.59, 12.67, 2.87, 67.872597),
]

ASPHERES = {  # K, A3 to A10, A11, A12
    1: (18.79, 0, 8.222e-06, 0, -1.784e-08, 0, 2.418e-11, 0, -2.173e-14, 0, 1.172e-17),
    2: (-0.202, -2.823e-06, 5.117e-07, -1.385e-06, 7.438e-08, 6.674e-10, -1.955e-10, 0, 0, 0, 0),
    3: (-1.17, 5.009e-05, -1.583e-05, 2.001e-07, 3.67e-08, 2.625e-10, -1.999e-10, -1.307e-12, 2.751e-13, 0, 0),
    27: (-5.426, 2.057e-05, 6.247e-06, 3.689e-07, -5.252e-09, -1.105e-10, 4.572e-11, 0, 0, 0, 0),
}  # fmt: skip


def rows(d8, d13, d20, d27):
    """(radius, thickness, (index, Abbe number)) for surfaces 1 to 27."""
    return [
        (171.646, 3.5, (1.76684, 46.8)),
        (19.739, 12.5, None),
        (-539.637, 0.25, (1.55389, 38.08)),
        (-163.356, 3, (1.88183, 40.58)),
        (60.741, 0.61, None),
        (78.448, 4.82, (1.74736, 44.94)),
        (21.754, 6.58, (1.79075, 26.83)),
        (362.657, d8, None),
        (39.263, 1.25, (1.84767, 24.1)),
        (20.304, 4.64, (1.56733, 49.37)),
        (-156.498, 4.69, None),
        (30.594, 3.06, (1.5134, 65.05)),
        (-150.945, d13, None),
        (INF, 1.87, None),  # stop
        (455.2, 1.36, (1.86536, 41.18)),
        (31.319, 3.31, None),
        (-21.513, 1, (1.62874, 51.57)),
        (-103.94, 0.17, None),
        (117.993, 2.85, (1.84724, 23.93)),
        (-47.729, d20, None),
        (29.259, 7.81, (1.49782, 82.48)),
        (-60.528, 0.13, None),
        (62.727, 1.01, (1.84875, 33.25)),
        (26.012, 11.02, (1.48749, 70.38)),
        (-25.881, 0.2, None),
        (-25.368, 1.3, (1.85026, 32.33)),
        (-71.523, d27, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angles):
    lens = Optic("US8199411B2/example-3")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == 14,
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    for angle in angles:
        lens.fields.add(y=angle)
    lens.wavelengths.add(D, is_primary=True)
    return lens


out = {}
for number, (focal, f_number, angle, *spaces) in enumerate(POSITIONS, start=1):
    lens = build(rows(*spaces), focal / f_number, (0, angle))
    lens.ray_tracer.set_aiming("robust")
    out[f"f_{number}"] = value(lens.paraxial.f2())
    y, u = lens.paraxial.marginal_ray()
    out[f"bf_{number}"] = -value(y[-2]) / value(u[-2])
    if number == 1:
        out["ih_1"] = abs(value(lens.trace_generic(0, 1, 0, 0, D).y))
print(json.dumps(out))
