"""US10268026B2/example-1: zoom lens, 9 elements, 1 to 1.011 mm, f/2.06 to 2.21. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8

POSITIONS = {  # focal length, F-number, half field, object distance, d7, d16, d18
    1: (1.0, 2.0578, 38.624, INF, 0.562, 0.2953, 0.6395),
    2: (0.9827, 2.0578, None, 26.993, 0.562, 0.2024, 0.7324),
    3: (1.0114, 2.21, None, 5.402, 0.4164, 0.1622, 0.9182),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.2595, -4.021e-02, -3.5389e-01, 8.1231e-01, -2.8594e+00),
    16: (0.0, 3.9172e-01, 7.631e-01, -6.1183e-02, 4.3105e+00),
}  # fmt: skip


def rows(d7, d16, d18):
    """Surfaces 1 to 22: radius, thickness, (index, Abbe number)."""
    return [
        (3.1165, 0.0865, (1.58887, 61.18)),  # 1
        (0.6081, 0.4599, None),
        (-1.8383, 0.0703, (1.64769, 33.72)),
        (-2.904, 0.0054, None),
        (2.9983, 0.1292, (1.91082, 35.25)),  # 5
        (-7.463, 0.2432, None),
        (INF, d7, None),
        (INF, 0.0054, None),  # 8: stop
        (0.9061, 0.2836, (1.49782, 82.57)),
        (-2.4942, 0.03, None),  # 10
        (1.3051, 0.1396, (1.816, 46.59)),
        (-4.005, 0.0541, (1.6398, 34.55)),
        (0.9171, 0.1896, None),
        (-1.0976, 0.1415, (1.74077, 27.74)),
        (3.1688, 0.1183, (1.85135, 40.1)),  # 15
        (-1.846, d16, None),
        (4.0638, 0.1269, (1.618, 63.34)),
        (-7.0747, d18, None),
        (INF, 0.0859, (1.5168, 64.2)),
        (INF, 0.0541, None),  # 20
        (INF, 0.0378, (1.5168, 64.2)),
        (INF, 0.0378, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle, distance=INF):
    lens = Optic("US10268026B2/example-1")
    lens.surfaces.add(index=0, thickness=distance)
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


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
for position, (focal, f_number, angle, distance, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number, angle or 0.0, distance=distance)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    # The half field is the angle of the chief ray. The same ray is traced with the object at
    # infinity. A close object point would be placed with the paraxial entrance pupil, and its
    # chief ray has another angle.
    if angle:
        out[f"ih_{position}"] = chief_ray_height(build(table, focal / f_number, angle))
print(json.dumps(out))
