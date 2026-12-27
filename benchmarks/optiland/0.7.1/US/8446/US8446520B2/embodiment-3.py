"""US8446520B2/embodiment-3: zoom lens, 8 elements, 5.242 to 12.221 mm, f/2.07 to 2.86. Optiland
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

POSITIONS = {  # focal length, F-number, half field, d4, d8, d14, d16, d18
    1: (5.242, 2.07092, 45.2836, 21.0288, 5.7474, 4.3088, 4.2712, 0.883415),
    2: (8.0004, 2.40703, None, 8.8031, 4.9089, 5.5978, 5.8264, 0.881216),
    3: (12.2208, 2.86353, None, 1.5, 2.9, 7.1913, 8.4646, 0.873095),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-2.38335, 5.13474e-04, -3.40371e-06, 2.93983e-08, -7.99911e-11, 0.0),
    3: (0.0, -3.1044e-07, 5.90876e-09, 0.0, 0.0, 0.0),
    5: (-0.511546, -3.37256e-06, -2.47048e-06, 1.54019e-07, -4.29662e-09, 0.0),
    10: (0.183293, -2.87629e-04, 5.82833e-06, -6.20443e-07, 1.88935e-08, 0.0),
    16: (0.0, 5.68928e-05, 1.42306e-05, -1.7217e-06, 8.29689e-08, -1.47e-09),
}  # fmt: skip


def rows(d4, d8, d14, d16, d18):
    """Surfaces 1 to 18: radius, thickness, (index, Abbe number)."""
    return [
        (137.475, 1.85, (1.68966, 53)),  # 1
        (7.496, 4.875, None),
        (13.062, 1.55, (1.99537, 20.7)),
        (16.139, d4, None),
        (10.441, 1.811, (1.8047, 41)),  # 5
        (-28.713, 0.3, None),
        (-30.994, 0.7, (1.8061, 33.3)),
        (12.274, d8, None),
        (INF, 0.3, None),  # 9: stop
        (10.047, 2.6, (1.68863, 52.8)),  # 10
        (-55.914, 0.3, None),
        (14.286, 1.53, (1.883, 40.8)),
        (-14.493, 0.4, (1.72825, 28.3)),
        (6.37, d14, None),
        (14.84, 1.527, (1.51443, 63.3)),  # 15
        (-66.892, d16, None),
        (INF, 0.9, (1.5168, 64.2)),
        (INF, d18, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8446520B2/embodiment-3")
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
