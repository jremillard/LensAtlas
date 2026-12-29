"""US9939621B2/example-6: zoom lens, 10 elements, 10.3 to 29.1 mm, f/3.56 to 5.66. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d6, d15, d17, d19
    1: (10.3, 3.56, 38.5, 19.196, 1.6, 4.618, 13.255682),
    2: (20.16, None, None, 6.353, 6.308, 8.326, 13.216922),
    3: (29.1, 5.66, 15.7, 2.334, 9.827, 12.191, 13.182409),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -1.989e-04, 4.989e-06, -2.793e-08, 0.0),
    4: (0.0, -2.392e-04, 5.104e-06, -1.433e-08, -2.533e-10),
    7: (0.0, -6.515e-05, -2.091e-07, -5.039e-09, 5.126e-10),
    16: (0.0, 2.128e-04, 3.675e-06, -3.902e-07, 6.158e-09),
    17: (0.0, 3.722e-04, 1.473e-06, -2.115e-07, 0.0),
    18: (0.0, 2.156e-05, 2.295e-06, -5.042e-08, 2.351e-10),
    19: (0.0, 5.297e-05, 1.731e-06, -3.031e-08, 5.877e-11),
}  # fmt: skip


def rows(d6, d15, d17, d19):
    """Surfaces 1 to 19: radius, thickness, (index, Abbe number)."""
    return [
        (45.595, 0.8, (1.603, 65.44)),  # 1
        (9.305, 3.897, None),
        (105.0, 1.0, (1.623, 58.163)),
        (14.94, 0.1, None),
        (12.251, 2.3, (2.001, 25.455)),  # 5
        (17.488, d6, None),
        (17.546, 2.764, (1.623, 58.163)),
        (-11.264, 0.8, (1.603, 38.028)),
        (-98.822, 1.5, None),
        (INF, 1.387, None),  # 10: stop
        (19.92, 0.8, (1.583, 46.422)),
        (7.418, 2.957, (1.498, 82.57)),
        (-30.797, 0.418, None),
        (69.148, 1.2, (1.498, 82.57)),
        (-235.478, d15, None),  # 15
        (84.505, 0.8, (1.623, 58.163)),
        (11.2, d17, None),
        (-48.331, 2.762, (1.583, 59.46)),
        (-13.37, d19, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9939621B2/example-6")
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
    lens = build(table, focal / (f_number or 4), angle or 0.0)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
