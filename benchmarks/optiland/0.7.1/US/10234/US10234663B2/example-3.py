"""US10234663B2/example-3: zoom lens, 18 elements, 10.3 to 145.499 mm, f/4.12 to 5.77. Optiland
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

POSITIONS = {  # focal length, F-number, half field, d5, d12, d13, d16, d27, d30
    1: (10.3, 4.12, 39.6554, 2.1, 22.21167, 3.2133, 4.08103, 1.60536, 13.949266),
    2: (59.49997, 5.76, None, 32.00138, 6.1934, 4.23594, 3.05839, 23.96409, 15.183683),
    3: (145.49942, 5.77, None, 41.35684, 2.2, 1.8, 5.49433, 31.36057, 14.947989),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (10.0, 1.38428e-05, 2.39881e-07, -9.46864e-09, 1.17699e-10, -5.2401e-13),
    23: (0.0, -1.65484e-05, 7.20023e-07, -8.24637e-09, 1.55522e-10, 0.0),
    27: (0.0, -5.2752e-05, 1.28445e-07, -5.41725e-09, 1.08848e-11, 0.0),
    30: (0.0, 3.58303e-05, -1.13073e-07, 6.69333e-10, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d12, d13, d16, d27, d30):
    """Surfaces 1 to 30: radius, thickness, (index, Abbe number)."""
    return [
        (125.4788, 1.635, (1.95, 29.37)),  # 1
        (42.8963, 8.6176, (1.49782, 82.57)),
        (-200.0, 0.1, None),
        (41.6251, 4.938, (1.816, 46.59)),
        (230.0985, d5, None),  # 5
        (500.0, 1.0, (1.851348, 40.1)),
        (9.5652, 3.8048, None),
        (-36.8357, 1.0, (1.883, 40.66)),
        (44.2906, 0.352, None),
        (18.6401, 4.2703, (1.80809, 22.74)),  # 10
        (-12.0124, 1.0, (1.90265, 35.72)),
        (83.8674, d12, None),
        (INF, d13, None),  # 13: stop
        (23.0558, 1.0, (1.883, 40.66)),
        (12.1495, 3.4115, (1.59319, 67.9)),  # 15
        (-46.471, d16, None),
        (13.479, 6.828, (1.816, 46.59)),
        (22.4551, 1.0, (1.85026, 32.35)),
        (10.9985, 2.0, None),
        (19.0986, 3.217, (1.5168, 63.88)),  # 20
        (-11.778, 1.0, (1.85026, 32.35)),
        (-21.0372, 1.5, None),
        (689.8893, 1.0, (1.8061, 40.73)),
        (15.3049, 2.846, None),
        (16.4239, 5.9978, (1.56732, 42.58)),  # 25
        (-8.0, 1.0, (1.851348, 40.1)),
        (-24.2284, d27, None),
        (-40.0, 1.6708, (1.49782, 82.57)),
        (-19.2635, 1.0, (1.83441, 37.28)),
        (-24.2511, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10234663B2/example-3")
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
