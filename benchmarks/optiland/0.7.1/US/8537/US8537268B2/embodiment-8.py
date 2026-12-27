"""US8537268B2/embodiment-8: zoom lens, 10 elements, 5.271 to 12.369 mm, f/2.07 to 2.8. Optiland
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

POSITIONS = {  # focal length, F-number, half field, d4, d8, d15, d17, d19
    1: (5.2709, 2.07058, 45.5394, 21.4345, 5.9883, 4.3396, 3.5408, 0.880999),
    2: (8.0455, 2.37355, None, 9.0602, 4.8062, 5.3349, 5.0839, 0.879407),
    3: (12.3689, 2.80491, None, 1.5, 3.0, 6.7548, 7.6512, 0.868375),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-2.53987, 6.02864e-04, -4.74973e-06, 5.1342e-08, -2.16011e-10, 2.55461e-29),
    5: (4.23399, -2.05015e-04, -6.25457e-06, 1.54072e-07, -7.2702e-09, 0.0),
    10: (-0.0388628, -2.24844e-04, 7.45501e-06, -7.339e-07, 2.23128e-08, 0.0),
    17: (0.0, 2.15833e-05, 1.28143e-05, -1.52561e-06, 7.60102e-08, -1.4695e-09),
}  # fmt: skip


def rows(d4, d8, d15, d17, d19):
    """Surfaces 1 to 19: radius, thickness, (index, Abbe number)."""
    return [
        (85.722, 1.85, (1.74993, 45.4)),  # 1
        (7.494, 3.546, None),
        (12.261, 2.1, (1.92286, 20.9)),
        (17.262, d4, None),
        (13.879, 2.2, (1.80359, 40.8)),  # 5
        (-25.952, 0.005, (1.56732, 42.8)),
        (-25.952, 0.57, (1.8061, 33.3)),
        (19.006, d8, None),
        (INF, 0.3, None),  # 9: stop
        (9.985, 2.65, (1.68863, 52.8)),  # 10
        (-75.404, 0.784, None),
        (10.972, 1.621, (1.83481, 42.7)),
        (-15.553, 0.005, (1.56732, 42.8)),
        (-15.553, 0.405, (1.72825, 28.3)),
        (5.717, d15, None),  # 15
        (12.483, 2.024, (1.60602, 57.4)),
        (178.731, d17, None),
        (INF, 0.9, (1.5168, 64.2)),
        (INF, d19, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8537268B2/embodiment-8")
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
