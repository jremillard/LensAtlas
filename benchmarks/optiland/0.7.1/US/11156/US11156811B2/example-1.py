"""US11156811B2/example-1: zoom lens, 21 elements, 24.72 to 270 mm, f/4.12 to 6.49. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d5, d14, d25, d30, d33, d36
    1: (24.72, 4.12, 38.69, 0.78, 27.67, 13.55, 10.82, 8.56, 13.5),
    2: (88.33, 5.4, 13.76, 37.66, 12.4, 4.4, 5.26, 14.11, 51.0),
    3: (270.0, 6.49, 4.58, 77.11, 3.24, 1.03, 2.06, 17.31, 73.5),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    26: (0.0, -1.21184e-05, 9.60901e-09, 1.00214e-10, -1.03515e-12, 3.97208e-15),
    27: (0.0, 1.23845e-05, -1.68216e-09, 6.82894e-11, -7.71348e-13, 3.45382e-15),
}  # fmt: skip


def rows(d5, d14, d25, d30, d33, d36):
    """Surfaces 1 to 36: radius, thickness, (index, Abbe number)."""
    return [
        (159.512, 1.9, (1.95375, 32.3)),  # 1
        (94.783, 7.64, (1.497, 81.5)),
        (-280.281, 0.15, None),
        (74.183, 5.04, (1.497, 81.5)),
        (210.431, d5, None),  # 5
        (209.593, 1.48, (1.83481, 42.7)),
        (22.877, 5.59, None),
        (-103.251, 1.15, (1.7725, 49.6)),
        (35.973, 1.91, (2.00069, 25.5)),
        (51.242, 0.2, None),  # 10
        (35.923, 4.14, (1.85478, 24.8)),
        (-149.524, 1.49, None),
        (-40.545, 1.05, (1.804, 46.6)),
        (2715.531, d14, None),
        (INF, 0.2, None),  # 15: stop
        (61.579, 2.82, (1.83481, 42.7)),
        (-93.492, 0.15, None),
        (37.023, 4.69, (1.497, 81.5)),
        (-30.4, 0.85, (2.001, 29.1)),
        (-83.562, 1.0, None),  # 20
        (-511.216, 0.86, (2.001, 29.1)),
        (54.812, 2.2, None),
        (-44.042, 0.8, (1.48749, 70.2)),
        (44.611, 2.79, (2.00069, 25.5)),
        (-607.875, d25, None),  # 25
        (38.604, 5.22, (1.58313, 59.4)),
        (-38.617, 0.18, None),
        (-1125.48, 1.0, (2.00069, 25.5)),
        (40.393, 6.9, (1.48749, 70.2)),
        (-30.465, d30, None),  # 30
        (66.593, 2.37, (1.89286, 20.4)),
        (560.562, 0.9, (1.83481, 42.7)),
        (28.225, d33, None),
        (-40.778, 1.11, (1.91082, 35.3)),
        (362.635, 3.46, (1.78472, 25.7)),  # 35
        (-56.995, d36, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11156811B2/example-1")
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
