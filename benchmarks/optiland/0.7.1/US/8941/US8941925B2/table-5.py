"""US8941925B2/table-5: zoom lens, 13 elements, 4.6 to 118.21 mm, f/3.4 to 6.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d13, d21, d23, d25, d27
    1: (4.6, 3.4, 40.1, 0.5, 21.477, 3.652, 2.971, 2.5, 1.129119),
    2: (23.32, 5.1, 9.6, 20.183, 6.898, 5.707, 4.318, 8.142, 1.129932),
    3: (118.21, 6.2, 2.0, 34.769, 0.55, 3.38, 16.324, 5.767, 1.131633),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 1.964e-04, -8.192e-07, -7.889e-09, 0.0),
    7: (0.0, 9.621e-05, 4.721e-06, 1.088e-07, 5.578e-09),
    15: (-1.0, -6.951e-05, -9.894e-06, -2.533e-07, -7.626e-08),
    16: (0.0, -6.76e-05, -1.161e-05, -1.752e-06, 0.0),
    22: (0.0, 3.497e-04, 1.071e-04, -8.486e-06, 1.665e-07),
    23: (0.0, 3.25e-04, 8.845e-05, -5.074e-06, 0.0),
    24: (0.0, -5.012e-04, -2.57e-06, -3.98e-07, -7.153e-09),
    25: (0.0, -5.89e-04, -9.475e-06, -3.322e-07, 0.0),
}  # fmt: skip


def rows(d5, d13, d21, d23, d25, d27):
    """Surfaces 1 to 27: radius, thickness, (index, Abbe number)."""
    return [
        (52.022, 1.2, (1.834, 37.3)),  # 1
        (26.69, 3.87, (1.437, 95.1)),
        (-815.0, 0.1, None),
        (26.245, 2.87, (1.59282, 68.6)),
        (141.051, d5, None),  # 5
        (277.755, 0.7, (1.76802, 49.2)),
        (6.109, 2.29, None),
        (23.476, 1.11, (1.834, 37.3)),
        (77.531, 1.28, None),
        (-11.291, 0.6, (1.72916, 54.7)),  # 10
        (18.397, 0.1, None),
        (14.18, 1.6, (1.92286, 20.9)),
        (214.655, d13, None),
        (INF, 0.0, None),  # 14: stop
        (6.882, 3.0, (1.58913, 61.2)),  # 15
        (-16.69, 0.1, None),
        (18.144, 1.77, (1.618, 63.4)),
        (-7.56, 0.5, (1.883, 40.8)),
        (5.941, 0.54, None),
        (8.192, 2.0, (1.48749, 70.4)),  # 20
        (-8.192, d21, None),
        (-16.371, 0.75, (1.4971, 81.6)),
        (20.81, d23, None),
        (11.5, 1.9, (1.54358, 55.7)),
        (38.151, d25, None),  # 25
        (INF, 0.8, (1.5168, 64.2)),
        (INF, d27, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8941925B2/table-5")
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
