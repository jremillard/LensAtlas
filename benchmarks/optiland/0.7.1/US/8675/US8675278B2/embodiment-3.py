"""US8675278B2/embodiment-3: zoom lens, 11 elements, 4.55 to 81.01 mm, f/3.6 to 6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d6, d12, d18, d22, d26
    1: (4.55, 3.6, 43.8, 0.406, 16.172, 6.521, 3.343, 0.5922),
    2: (19.0, 5.0, 11.4, 15.463, 5.461, 9.821, 8.994, 0.595217),
    3: (81.01, 6.0, 2.9, 27.615, 0.9, 18.997, 2.675, 0.586988),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, 5.852e-05, -4.608e-06, 4.828e-08, 0.0),
    11: (0.0, -3.453e-04, -3.329e-05, 2.48e-06, -3.847e-08),
    12: (0.0, -2.434e-04, -3.781e-05, 3.12e-06, -5.9e-08),
    14: (-1.0, -3.328e-05, -6.212e-06, 4.129e-06, -3.858e-07),
    15: (0.0, 2.419e-04, 2.412e-05, -1.614e-06, 0.0),
    19: (0.0, -2.825e-04, 4.947e-05, -4.111e-06, 8.523e-08),
    20: (0.0, 2.756e-03, -1.762e-04, 1.763e-06, 6.352e-08),
    21: (0.0, 2.669e-03, -1.955e-04, 4.627e-06, 0.0),
}  # fmt: skip


def rows(d6, d12, d18, d22, d26):
    """Surfaces 1 to 26: radius, thickness, (index, Abbe number)."""
    return [
        (31.385, 0.9, (2.00069, 25.5)),  # 1
        (23.914, 0.193, None),
        (24.169, 3.449, (1.4586, 90.2)),
        (-5256.652, 0.1, None),
        (28.77, 2.315, (1.59282, 68.6)),  # 5
        (100.708, d6, None),
        (49.725, 0.7, (1.85135, 40.1)),
        (5.397, 2.544, None),
        (-33.259, 0.7, (1.72916, 54.7)),
        (9.886, 0.1, None),  # 10
        (7.759, 1.631, (2.00272, 19.3)),
        (19.234, d12, None),
        (INF, 0.6, None),  # 13: stop
        (5.603, 1.929, (1.497, 81.6)),
        (-13.345, 0.1, None),  # 15
        (5.649, 0.984, (1.5168, 64.2)),
        (6.76, 0.5, (2.00069, 25.5)),
        (4.108, d18, None),
        (13.643, 2.365, (1.54358, 55.7)),
        (-11.421, 0.1, None),  # 20
        (-13.735, 0.7, (1.60641, 27.2)),
        (-751.067, d22, None),
        (INF, 0.3, (1.5168, 64.2)),
        (INF, 0.56, None),
        (INF, 0.5, (1.5168, 64.2)),  # 25
        (INF, d26, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8675278B2/embodiment-3")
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
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
