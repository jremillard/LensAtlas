"""US7593164B2/example-3: zoom lens, 12 elements, 5.045 to 58.729 mm, f/2.85 to 3.63. Optiland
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

POSITIONS = {  # focal length, F-number, half field, d5, d11, d18, d20, d24
    1: (5.045, 2.85, 38.694, 0.5, 23.4401, 2.0, 3.2457, 1.198541),
    2: (17.457, 3.639, None, 13.2599, 8.3454, 4.0937, 5.9611, 1.197768),
    3: (58.729, 3.631, None, 24.6092, 0.8201, 3.0614, 7.0705, 1.198087),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    19: (0.0, -2.3438e-03, 8.7115e-05, -3.0565e-06, -1.0968e-08),
    20: (0.0, -4.4583e-03, 8.1245e-05, -1.3094e-05, -4.646e-07),
    21: (0.0, 6.3402e-04, 5.5287e-05, -1.8789e-06, 3.4962e-08),
    22: (0.0, 7.4232e-04, 3.9793e-05, -8.6467e-07, 2.8748e-08),
}  # fmt: skip


def rows(d5, d11, d18, d20, d24):
    """Surfaces 1 to 24: radius, thickness, (index, Abbe number)."""
    return [
        (44.541, 1.5, (1.84666, 23.78)),  # 1
        (27.263, 6.0, (1.48749, 70.45)),
        (625.513, 0.1, None),
        (25.575, 3.6, (1.713, 53.93)),
        (73.822, d5, None),  # 5
        (68.258, 0.9, (1.883, 40.8)),
        (9.313, 4.6, None),
        (-23.877, 0.7, (1.713, 53.93)),
        (11.337, 1.2, None),
        (13.615, 2.5, (1.92286, 20.88)),  # 10
        (51.596, d11, None),
        (60.702, 1.4, (1.7725, 49.65)),
        (-29.384, 0.25, None),
        (INF, 0.87, None),  # 14: stop
        (11.418, 3.0, (1.60342, 38)),  # 15
        (-8.031, 2.0, (1.8061, 33.27)),
        (5.139, 3.7, (1.717, 47.99)),
        (-12.324, d18, None),
        (8.368, 1.6, (1.607, 27.1)),
        (3.641, d20, None),  # 20
        (33.687, 3.2, (1.53048, 55.72)),
        (-9.41, 2.91, None),
        (INF, 1.1, (1.5168, 64.2)),
        (INF, d24, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7593164B2/example-3")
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
