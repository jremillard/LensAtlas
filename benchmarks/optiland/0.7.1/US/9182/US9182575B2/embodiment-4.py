"""US9182575B2/embodiment-4: zoom lens, 8 elements, 4.636 to 22.022 mm, f/2.9 to 6.12. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d4, d13, d15, d17
    1: (4.6355, 2.89659, 41.291, 15.054, 4.736, 2.382, 0.831408),
    2: (10.1748, 4.46169, None, 4.438, 9.521, 3.604, 0.83347),
    3: (22.0218, 6.12235, None, 0.3, 23.418, 2.978, 0.688026),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, -9.6647e-05, -1.47019e-06, 1.64608e-07, -3.66265e-09, 1.71491e-11, 3.69371e-13, -4.12022e-15),
    2: (-0.743416, 3.61467e-05, -1.18123e-05, 1.59746e-06, -1.19135e-07, 5.16044e-09, -1.12667e-10, 9.02143e-13),
    5: (0.0, -2.7401e-04, -3.07773e-05, 1.13844e-05, -2.72034e-06, 3.0931e-07, -1.35981e-08, 0.0),
    14: (0.0, -3.97245e-04, -1.62382e-05, 6.14516e-06, -4.16218e-07, 1.39981e-09, 4.13302e-10, -6.82361e-12),
    15: (0.0, -2.29091e-04, -4.29717e-05, 9.36646e-06, -5.93566e-07, 5.24991e-09, 4.02615e-10, -7.10074e-12),
}  # fmt: skip


def rows(d4, d13, d15, d17):
    """Surfaces 1 to 17: radius, thickness, (index, Abbe number)."""
    return [
        (64.983, 0.3, (1.8047, 41)),  # 1
        (4.86, 2.122, None),
        (9.188, 1.454, (2.00272, 19.3)),
        (15.842, d4, None),
        (5.806, 1.19, (1.80436, 40.9)),  # 5
        (28.108, 0.15, None),
        (5.419, 1.491, (1.497, 81.6)),
        (23.254, 0.01, (1.56732, 42.8)),
        (23.254, 0.3, (1.84666, 23.8)),
        (3.877, 0.635, None),  # 10
        (23.306, 0.71, (1.83481, 42.7)),
        (-23.306, 0.423, None),
        (INF, d13, None),  # 13: stop
        (20.071, 1.443, (1.52996, 55.8)),
        (-38.109, d15, None),  # 15
        (INF, 0.78, (1.5168, 64.2)),
        (INF, d17, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9182575B2/embodiment-4")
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
