"""US9939621B2/example-5: zoom lens, 9 elements, 10.3 to 29.1 mm, f/3.56 to 5.66. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d6, d13, d15, d17
    1: (10.3, 3.56, 38.5, 18.352, 1.6, 5.209, 13.294953),
    2: (18.707, None, None, 7.209, 6.675, 7.356, 13.293148),
    3: (29.1, 5.66, 15.7, 2.442, 12.11, 10.609, 13.287564),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 5.701e-06, 3.172e-06, -2.105e-08, 0.0),
    4: (0.0, -3.719e-06, 3.592e-06, -2.523e-09, -2.835e-10),
    7: (0.0, -8.356e-05, -4.804e-08, 3.953e-08, -1.452e-09),
    14: (0.0, 5.37e-04, -1.971e-05, 5.561e-07, -1.276e-08),
    15: (0.0, 7.313e-04, -1.349e-05, 7.835e-08, 0.0),
    16: (0.0, 9.44e-05, 2.643e-06, -5.709e-08, 2.373e-10),
    17: (0.0, 1.188e-04, 1.67e-06, -2.423e-08, -1.067e-11),
}  # fmt: skip


def rows(d6, d13, d15, d17):
    """Surfaces 1 to 17: radius, thickness, (index, Abbe number)."""
    return [
        (88.142, 0.8, (1.603, 65.44)),  # 1
        (9.905, 2.982, None),
        (210.317, 1.0, (1.623, 58.163)),
        (14.471, 0.351, None),
        (11.109, 2.232, (2.001, 25.455)),  # 5
        (15.535, d6, None),
        (12.853, 0.8, (1.689, 31.16)),
        (9.651, 2.483, (1.498, 82.57)),
        (-25.272, 1.5, None),
        (INF, 2.982, None),  # 10: stop
        (38.663, 2.959, (1.498, 82.57)),
        (-7.387, 0.8, (1.583, 46.422)),
        (-18.053, d13, None),
        (62.59, 0.8, (1.623, 58.163)),
        (11.5, d15, None),  # 15
        (-30.304, 2.9, (1.583, 59.46)),
        (-11.634, d17, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9939621B2/example-5")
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
