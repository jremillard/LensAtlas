"""US9019622B2/example-1: zoom lens, 13 elements, 4.407 to 176.3 mm, f/2.91 to 6.08. Optiland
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

POSITIONS = {  # focal length, F-number, half field, d5, d13, d21, d24, d28
    1: (4.4075, 2.90944, 44.164, 0.90008, 34.0504, 7.45633, 5.72394, 0.52972),
    2: (15.7, 3.97722, None, 21.69449, 12.025, 7.9162, 15.19647, 0.528578),
    3: (47.60001, 4.78754, None, 43.46347, 5.16835, 6.0854, 23.65638, 0.527087),
    4: (176.30006, 6.08031, None, 57.97994, 1.84997, 34.64074, 3.03952, 0.527383),
}

ASPHERES = {  # surface: K, A4, A6, A8
    15: (-0.8371, 3.31498e-05, -1.97146e-06, 0.0),
    16: (0.0, 5.40906e-05, -2.86274e-06, 1.60868e-08),
}  # fmt: skip


def rows(d5, d13, d21, d24, d28):
    """Surfaces 1 to 28: radius, thickness, (index, Abbe number)."""
    return [
        (76.9288, 1.8, (1.91082, 35.25)),  # 1
        (47.9825, 6.0, (1.437, 95)),
        (-221.3615, 0.2, None),
        (42.5678, 3.8, (1.49782, 82.57)),
        (176.2978, d5, None),  # 5
        (281.2471, 1.1, (1.90265, 35.73)),
        (8.5375, 4.35, None),
        (-47.3993, 0.9, (1.788, 47.35)),
        (22.7834, 0.2, None),
        (14.2653, 4.6, (1.80518, 25.45)),  # 10
        (-19.6976, 0.6, None),
        (-15.7768, 0.8, (1.7725, 49.62)),
        (87.9533, d13, None),
        (INF, 0.75, None),  # 14: stop
        (10.0167, 2.4, (1.59201, 67.05)),  # 15
        (-52.0434, 0.2, None),
        (8.6454, 2.4, (1.49782, 82.57)),
        (82.1508, 1.0, (1.834, 37.18)),
        (6.7178, 1.1, None),
        (113.4489, 1.5, (1.49782, 82.57)),  # 20
        (-25.2898, d21, None),
        (16.3759, 1.8, (1.58913, 61.22)),
        (-182.2597, 0.8, (1.80518, 25.45)),
        (65.6111, d24, None),
        (INF, 0.21, (1.5168, 63.88)),  # 25
        (INF, 0.39, None),
        (INF, 0.5, (1.5168, 63.88)),
        (INF, d28, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9019622B2/example-1")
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
