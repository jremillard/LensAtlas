"""US7593165B2/example-2: zoom lens, 11 elements, 5.045 to 58.728 mm, f/2.85 to 3.72. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d5, d11, d17, d19, d23
    1: (5.045, 2.85, 38.672, 0.5, 23.7817, 1.9247, 3.0716, 1.199632),
    2: (17.457, 3.66, None, 13.501, 9.0898, 4.5351, 5.5886, 1.199753),
    3: (58.728, 3.723, None, 25.2626, 2.114, 4.1011, 6.5018, 1.19853),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (0.0, -1.2969e-04, -3.0803e-06, 2.957e-07, -1.0851e-08),
    18: (0.0, -3.5251e-04, 3.6953e-05, -2.7487e-06, 1.0236e-07),
    19: (0.0, -1.8125e-04, 9.0172e-05, -8.9051e-06, 3.3805e-07),
    20: (0.0, 6.9924e-04, 3.5395e-05, -1.2193e-06, 2.5073e-08),
    21: (0.0, 6.1531e-04, 4.6297e-05, -1.8354e-06, 5.167e-08),
}  # fmt: skip


def rows(d5, d11, d17, d19, d23):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (50.395, 1.5, (1.84666, 23.78)),  # 1
        (26.56, 4.9, (1.48749, 70.45)),
        (523.361, 0.1, None),
        (26.474, 3.3, (1.8042, 46.49)),
        (84.037, d5, None),  # 5
        (44.137, 0.9, (1.883, 40.8)),
        (8.745, 4.3, None),
        (-18.437, 0.7, (1.713, 53.93)),
        (12.11, 1.4, None),
        (15.082, 2.0, (1.92286, 20.88)),  # 10
        (62.42, d11, None),
        (INF, 0.1, None),  # 12: stop
        (16.978, 1.7, (1.8061, 40.71)),
        (-42.885, 2.3, None),
        (24.047, 2.0, (1.84666, 23.78)),  # 15
        (7.899, 3.2, (1.51823, 58.96)),
        (-11.468, d17, None),
        (45.212, 2.6, (1.607, 27.1)),
        (6.247, d19, None),
        (29.985, 3.6, (1.53048, 55.72)),  # 20
        (-10.329, 3.121, None),
        (INF, 1.1, (1.5168, 64.2)),
        (INF, d23, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7593165B2/example-2")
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
