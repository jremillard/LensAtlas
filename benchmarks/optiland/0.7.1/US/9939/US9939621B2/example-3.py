"""US9939621B2/example-3: zoom lens, 9 elements, 10.3 to 29.1 mm, f/3.56 to 5.66. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d6, d14, d16, d18
    1: (10.3, 3.56, 38.5, 18.137, 1.6, 5.189, 13.303709),
    2: (18.663, None, None, 7.139, 6.535, 7.498, 13.306255),
    3: (29.1, 5.66, 15.7, 2.319, 12.018, 10.589, 13.308762),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -1.154e-06, 3.285e-06, -2.143e-08, 0.0),
    4: (0.0, -3.977e-06, 3.056e-06, 9.547e-09, -4.065e-10),
    7: (0.0, -5.971e-05, -1.038e-06, 6.985e-08, -1.544e-09),
    15: (0.0, 5.899e-04, -2.242e-05, 3.797e-07, -1.428e-09),
    16: (0.0, 8.486e-04, -2.24e-05, 2.918e-07, 0.0),
    17: (0.0, 9.517e-05, 3.227e-06, -6.273e-08, 2.917e-10),
    18: (0.0, 9.73e-05, 2.655e-06, -3.199e-08, 6.854e-11),
}  # fmt: skip


def rows(d6, d14, d16, d18):
    """Surfaces 1 to 18: radius, thickness, (index, Abbe number)."""
    return [
        (81.55, 0.8, (1.603, 65.44)),  # 1
        (9.681, 3.069, None),
        (328.483, 1.0, (1.623, 58.163)),
        (14.895, 0.345, None),
        (11.373, 2.2, (2.001, 25.455)),  # 5
        (16.225, d6, None),
        (17.158, 2.493, (1.619, 63.854)),
        (-13.864, 0.157, None),
        (-13.612, 0.8, (1.648, 33.723)),
        (-40.184, 1.5, None),  # 10
        (INF, 2.911, None),  # 11: stop
        (17.888, 0.8, (1.583, 46.422)),
        (6.85, 3.05, (1.498, 82.57)),
        (-29.219, d14, None),
        (62.039, 0.8, (1.623, 58.163)),  # 15
        (11.5, d16, None),
        (-26.508, 2.9, (1.583, 59.46)),
        (-11.123, d18, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9939621B2/example-3")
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
