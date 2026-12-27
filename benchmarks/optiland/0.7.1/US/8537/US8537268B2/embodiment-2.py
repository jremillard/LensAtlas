"""US8537268B2/embodiment-2: zoom lens, 8 elements, 4.64 to 10.299 mm, f/2.07 to 2.63. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d10, d14, d16, d18
    1: (4.6399, 2.07, 49.4321, 23.717, 2.0017, 5.0003, 2.55, 0.881381),
    2: (6.9129, 2.29, None, 11.5906, 1.9854, 6.3431, 3.5045, 0.887151),
    3: (10.2992, 2.63, None, 3.467, 1.4553, 8.1913, 5.1991, 0.874544),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-0.889541, 3.99666e-05, 1.70635e-07, 7.94855e-09, -1.19853e-11, 0.0),
    3: (0.0, -2.98869e-05, 0.0, 0.0, 0.0, 0.0),
    6: (-0.558335, 1.94814e-06, -1.25348e-06, -1.13996e-09, 3.40693e-10, 0.0),
    11: (0.0, -3.87944e-04, 8.43364e-08, -6.23411e-08, 5.24843e-10, 0.0),
    15: (0.0, -7.19125e-05, 0.0, 0.0, 0.0, 0.0),
    16: (0.0, 1.04407e-05, 7.96592e-06, -8.57725e-07, 3.18421e-08, -4.36684e-10),
}  # fmt: skip


def rows(d4, d10, d14, d16, d18):
    """Surfaces 1 to 18: radius, thickness, (index, Abbe number)."""
    return [
        (134.729, 1.915, (1.68966, 53)),  # 1
        (6.506, 5.548, None),
        (12.445, 1.668, (1.99537, 20.7)),
        (16.85, d4, None),
        (INF, 0.3, None),  # 5: stop
        (10.151, 1.404, (1.8047, 41)),
        (50.08, 1.018, None),
        (20.766, 1.376, (1.835, 43)),
        (-135.524, 0.4, (1.80518, 25.5)),
        (8.58, d10, None),  # 10
        (8.135, 2.596, (1.68863, 52.8)),
        (-20.122, 0.3, None),
        (16.023, 0.724, (1.72825, 28.3)),
        (6.262, d14, None),
        (12.028, 2.082, (1.51443, 63.3)),  # 15
        (257.773, d16, None),
        (INF, 0.9, (1.5168, 64.2)),
        (INF, d18, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8537268B2/embodiment-2")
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
