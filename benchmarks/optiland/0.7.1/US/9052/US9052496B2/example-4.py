"""US9052496B2/example-4: zoom lens, 12 elements, 12.247 to 117.568 mm, f/4 to 6.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d5, d11, d19, d21
    1: (12.247, 4.0, 42.3, 0.5, 28.33, 1.806, 4.592),
    2: (34.009, 5.5, None, 16.51, 12.398, 5.015, 15.148),
    3: (117.568, 6.2, None, 39.263, 1.0, 9.46, 18.516),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (0.0, 1.728e-07, 2.6974e-07, 1.8914e-10, -9.8172e-12, 0.0),
    9: (0.0, 9.509e-06, 2.1983e-07, 2.2921e-09, -2.4096e-11, 0.0),
    13: (0.0, -1.58e-05, 4.5e-07, -2.3463e-08, 1.7222e-10, -5.4219e-12),
    14: (0.0, -1.8634e-06, 1.8315e-07, -2.8586e-08, -7.7086e-11, -1.9235e-12),
    18: (0.0, 4.136e-05, 2.301e-06, -6.8235e-08, 0.0, 0.0),
    19: (0.0, 2.4772e-04, 3.6931e-06, -8.0091e-08, 0.0, 0.0),
    20: (0.0, 1.4773e-05, -4.5608e-07, -1.9724e-08, 5.8799e-10, 0.0),
    21: (0.0, 3.0185e-05, -3.671e-07, -5.2205e-08, 1.157e-09, 0.0),
    22: (0.0, -2.2915e-05, 1.5349e-07, 2.2202e-09, -1.7048e-11, 0.0),
    23: (0.0, -2.0317e-05, -1.9223e-07, 5.5225e-09, -2.6769e-11, 0.0),
}  # fmt: skip


def rows(d5, d11, d19, d21):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (48.252, 1.4, (2.00069, 25.46)),  # 1
        (37.307, 6.7, (1.497, 81.61)),
        (296.695, 0.1, None),
        (56.167, 3.472, (1.603, 65.44)),
        (180.333, d5, None),  # 5
        (109.46, 1.2, (1.883, 40.76)),
        (13.5, 4.634, None),
        (-27.368, 1.1, (1.72903, 54.04)),
        (29.555, 1.44, None),
        (25.732, 2.3, (1.94595, 17.98)),  # 10
        (83.935, d11, None),
        (INF, 1.3, None),  # 12: stop
        (10.255, 2.941, (1.497, 81.54)),
        (60.947, 3.152, None),
        (27.962, 5.449, (1.63854, 55.38)),  # 15
        (-7.872, 0.8, (1.883, 40.76)),
        (-592.74, 0.3, None),
        (13.368, 2.8, (1.51633, 64.14)),
        (-230.393, d19, None),
        (166.407, 1.0, (1.80139, 45.45)),  # 20
        (11.821, d21, None),
        (179.705, 4.603, (1.4971, 81.56)),
        (-22.868, 15.653, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9052496B2/example-4")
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
