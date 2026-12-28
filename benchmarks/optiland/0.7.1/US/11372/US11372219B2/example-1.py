"""US11372219B2/example-1: zoom lens, 17 elements, 9.27 to 17.46 mm, f/4.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d12, d13, d19, d28
    1: (9.27, 4.12, 66.8, 26.03, 1.74, 2.57, 3.78),
    2: (15.01, 4.12, 55.25, 9.3, 1.5, 2.81, 15.38),
    3: (17.46, 4.12, 51.1, 5.63, 1.29, 3.02, 20.36),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.642079, -1.67651e-06, -1.30501e-08, 4.21956e-11, -1.01055e-13, 9.31274e-17, -3.1145e-20),
    5: (0.0, -1.266e-05, 1.7215e-08, -1.25479e-10, 3.20866e-13, -3.46049e-16, 1.2267e-19),
    28: (0.0, 3.4113e-05, 2.90832e-08, 6.35358e-10, -1.40125e-11, 7.64931e-14, -1.99974e-16),
}  # fmt: skip


def rows(d12, d13, d19, d28):
    """Surfaces 1 to 30: radius, thickness, (index, Abbe number)."""
    return [
        (44.458, 2.9, (1.804, 46.6)),  # 1
        (21.248, 9.83, None),
        (38.785, 2.3, (1.497, 81.5)),
        (26.035, 6.13, None),
        (31.722, 2.1, (2.00069, 25.5)),  # 5
        (18.751, 6.88, None),
        (67.844, 1.3, (2.0509, 26.9)),
        (21.412, 7.04, None),
        (-40.538, 1.15, (1.59522, 67.7)),
        (113.373, 0.15, None),  # 10
        (41.751, 5.82, (1.85478, 24.8)),
        (-54.444, d12, None),
        (INF, d13, None),  # 13: stop
        (29.425, 0.65, (1.95906, 17.5)),
        (12.383, 5.58, (1.85025, 30.1)),  # 15
        (-479.967, 0.63, None),
        (-43.276, 0.65, (1.883, 40.8)),
        (15.694, 4.25, (1.92286, 20.9)),
        (-144.898, d19, None),
        (15.094, 0.95, (2.0509, 26.9)),  # 20
        (11.832, 6.44, (1.497, 81.5)),
        (-58.021, 0.15, None),
        (17.203, 0.95, (2.0509, 26.9)),
        (9.945, 8.78, (1.497, 81.5)),
        (-41.419, 0.77, None),  # 25
        (-22.608, 1.39, (1.90043, 37.4)),
        (18.717, 8.38, (1.497, 81.5)),
        (-31.438, d28, None),
        (-53.451, 4.29, (1.804, 46.6)),
        (-31.058, 13.49, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11372219B2/example-1")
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
