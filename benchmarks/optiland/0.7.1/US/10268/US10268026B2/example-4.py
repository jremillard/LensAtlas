"""US10268026B2/example-4: lens with several focus positions, 9 elements, 1 to 0.984 mm, f/2.05.
Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8

POSITIONS = {  # focal length, F-number, half field, object distance, d16, d18
    1: (1.0, 2.051, 38.624, INF, 0.277, 0.675),
    2: (0.996, 2.051, None, 107.787, 0.254, 0.698),
    3: (0.984, 2.051, None, 27.011, 0.19, 0.762),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.2534, -2.9535e-02, -3.0881e-01, 7.8703e-01, -2.6992e+00),
    16: (0.0, 4.0859e-01, 8.1892e-01, -3.512e-01, 3.6169e+00),
}  # fmt: skip


def rows(d16, d18):
    """Surfaces 1 to 22: radius, thickness, (index, Abbe number)."""
    return [
        (2.1637, 0.0865, (1.6516, 58.57)),  # 1
        (0.6042, 0.4694, None),
        (-1.7507, 0.0703, (1.67, 57.35)),
        (-2.5109, 0.0054, None),
        (2.4999, 0.1198, (1.9108, 35.25)),  # 5
        (-52.2956, 0.2432, None),
        (INF, 0.569, None),
        (INF, 0.0054, None),  # 8: stop
        (0.937, 0.2274, (1.4978, 82.57)),
        (-2.6585, 0.03, None),  # 10
        (1.291, 0.1576, (1.816, 46.59)),
        (-2.8071, 0.0541, (1.6398, 34.55)),
        (0.9366, 0.2032, None),
        (-1.1194, 0.1622, (1.7408, 27.74)),
        (3.0615, 0.1191, (1.8513, 40.1)),  # 15
        (-1.9609, d16, None),
        (3.3931, 0.1295, (1.618, 63.34)),
        (-9.4947, d18, None),
        (INF, 0.0859, (1.5168, 64.2)),
        (INF, 0.0541, None),  # 20
        (INF, 0.0378, (1.5168, 64.2)),
        (INF, 0.0378, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle, distance=INF):
    lens = Optic("US10268026B2/example-4")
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
for position, (focal, f_number, angle, distance, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number, angle or 0.0, distance=distance)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(build(table, focal / f_number, 0.0))
    # The half field is the angle of the chief ray. The same ray is traced with the object at
    # infinity. A close object point would be placed with the paraxial entrance pupil, and its
    # chief ray has another angle.
    if angle:
        out[f"ih_{position}"] = chief_ray_height(build(table, focal / f_number, angle))
print(json.dumps(out))
