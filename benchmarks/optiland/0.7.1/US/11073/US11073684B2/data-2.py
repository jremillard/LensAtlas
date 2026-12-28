"""US11073684B2/data-2: zoom lens, 11 elements, 16.37 to 53.28 mm, f/3.84 to 5.84. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d3, d9, d12, d14, d21
    1: (16.37, 3.84, 31.42, 1.0, 20.26, 6.26, 2.22, 35.6),
    2: (34.52, 4.98, 16.16, 15.73, 6.37, 6.33, 1.85, 50.02),
    3: (53.28, 5.84, 10.63, 27.04, 2.3, 6.54, 1.27, 59.56),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    4: (0.0, 3.40292e-06, -1.0186e-08, 9.24689e-12, 0.0, 0.0),
    20: (0.0, -2.08307e-04, 2.9106e-06, -1.29153e-07, 3.29179e-09, -3.47581e-11),
    21: (-39.1679, 1.29989e-04, 7.26953e-07, -4.36629e-08, 2.14923e-09, -2.27788e-11),
}  # fmt: skip


def rows(d3, d9, d12, d14, d21):
    """Surfaces 1 to 21: radius, thickness, (index, Abbe number)."""
    return [
        (50.263, 1.5, (1.84666, 23.8)),  # 1
        (38.708, 5.77, (1.6516, 58.5)),
        (307.011, d3, None),
        (38.523, 1.1, (1.95375, 32.3)),
        (10.858, 6.82, None),  # 5
        (-40.949, 0.9, (1.65844, 50.9)),
        (27.291, 1.0, None),
        (22.625, 2.65, (1.89286, 20.4)),
        (346.462, d9, None),
        (-144.105, 1.5, (1.48749, 70.2)),  # 10
        (-31.973, 1.5, None),
        (INF, d12, None),  # 12: stop
        (-34.224, 0.8, (1.7725, 49.6)),
        (-267.275, d14, None),
        (11.193, 4.16, (1.497, 81.5)),  # 15
        (82.62, 0.3, None),
        (21.75, 4.18, (1.53775, 74.7)),
        (-18.579, 1.0, (1.90366, 31.3)),
        (-25.563, 0.54, None),
        (-95.955, 1.0, (1.8322, 40.1)),  # 20
        (30.818, d21, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11073684B2/data-2")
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
