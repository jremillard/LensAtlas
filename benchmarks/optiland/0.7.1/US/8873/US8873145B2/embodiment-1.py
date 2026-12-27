"""US8873145B2/embodiment-1: zoom lens, 9 elements, 14.49 to 40.53 mm, f/3.64 to 5.82. Optiland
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

POSITIONS = {  # focal length, F-number, half field, d6, d14, d16, d18
    1: (14.4901, 3.64071, 40.7465, 17.0129, 2.1442, 6.4901, 14.198827),
    2: (24.2333, 5.30497, None, 6.6327, 6.6384, 7.1788, 14.198219),
    3: (40.5299, 5.82465, None, 0.6, 13.479, 9.2741, 14.197166),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -3.04224e-05, -3.39736e-07, 0.0, 0.0),
    3: (0.0, 8.94998e-05, -1.77785e-06, 3.92646e-08, -3.91376e-10),
    4: (0.0, 7.11423e-05, -1.79171e-06, 2.824e-08, -2.93586e-10),
    7: (0.0, -4.57043e-05, -8.52737e-08, 3.62974e-09, -1.40385e-09),
    8: (0.0, 4.15779e-05, -2.33061e-07, -3.9885e-09, -1.29915e-09),
    15: (0.0, 1e-04, -1.10837e-05, 2.79906e-07, -2.65808e-09),
    16: (0.0, 1.21515e-04, -1.15513e-05, 1.97566e-07, -9.89769e-10),
    17: (0.0, 7.90705e-05, -1.0313e-06, 1.21938e-08, -8.96221e-11),
    18: (0.0, 5.7384e-05, -1.13324e-06, 1.4322e-08, -1.00247e-10),
}  # fmt: skip


def rows(d6, d14, d16, d18):
    """Surfaces 1 to 18: radius, thickness, (index, Abbe number)."""
    return [
        (16.4228, 0.8, (1.854, 40.4)),  # 1
        (8.6988, 5.3536, None),
        (-16.2434, 0.5, (1.587, 59.6)),
        (-1000.0, 0.2, None),
        (21.9019, 1.252, (1.94595, 18)),  # 5
        (40.032, d6, None),
        (11.8996, 2.0215, (1.772, 50)),
        (-1000.0, 1.0, None),
        (INF, 2.0, None),  # 9: stop
        (25.4738, 0.5899, (1.90366, 31.3)),  # 10
        (7.3484, 2.7095, (1.497, 81.6)),
        (-33.6811, 1.5, None),
        (33.6399, 1.2, (1.58144, 40.9)),
        (-86.3438, d14, None),
        (89.0119, 0.4, (1.772, 50)),  # 15
        (10.6413, d16, None),
        (43.3275, 3.1962, (1.772, 50)),
        (-62.3352, d18, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8873145B2/embodiment-1")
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
