"""US8786956B2/example-6: zoom lens, 11 elements, 9.225 to 17.55 mm, f/3.68 to 4.63. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d6, d17, d19, d23
    1: (9.225, 3.683, 49.536, 25.187, 1.6, 3.659, 1.999132),
    2: (12.728, 4.032, None, 11.893, 5.14, 4.058, 1.998195),
    3: (17.55, 4.627, None, 2.238, 9.983, 4.523, 2.000042),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 6.37135e-05, -2.416e-07, 7.43044e-10, -2.0392e-12, 3.77698e-15, -2.28613e-18),
    2: (0.0, 4.57346e-05, -8.96849e-09, -1.02295e-09, -2.21792e-12, 5.78397e-15, 2.45468e-17),
    17: (0.0, 1.04588e-04, -1.28452e-07, 1.23395e-09, 2.93656e-11, -2.11194e-12, 0.0),
}  # fmt: skip


def rows(d6, d17, d19, d23):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (146.28, 2.6, (1.8086, 40.41)),  # 1
        (20.155, 7.517, None),
        (-43.716, 1.465, (1.713, 53.93)),
        (16.18, 6.136, None),
        (34.034, 3.369, (1.90366, 31.31)),  # 5
        (1351.019, d6, None),
        (14.251, 1.604, (1.84666, 23.78)),
        (10.891, 2.514, (1.56732, 42.85)),
        (-61.652, 4.61, None),
        (INF, 2.927, None),  # 10: stop
        (-11.716, 1.401, (1.8061, 33.27)),
        (-56.007, 0.3, None),
        (15.119, 0.7, (1.8042, 46.49)),
        (9.318, 5.696, (1.497, 81.61)),
        (-14.974, 0.3, None),  # 15
        (40.825, 2.398, (1.58913, 61.24)),
        (-6110.533, d17, None),
        (62.421, 0.8, (1.83481, 42.72)),
        (18.031, d19, None),
        (28.631, 3.292, (1.5168, 64.2)),  # 20
        (-108.15, 11.5, None),
        (INF, 3.0, (1.5168, 64.2)),
        (INF, d23, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8786956B2/example-6")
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
