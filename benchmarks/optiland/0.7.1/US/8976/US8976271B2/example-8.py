"""US8976271B2/example-8: zoom lens, 13 elements, 4.42 to 148.25 mm, f/2.7 to 5.03. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d5, d11, d12, d19, d21, d24
    1: (4.42, 2.7, 37.01, 0.92, 31.72, 12.69, 2.68, 3.22, 8.78),
    2: (12.77, 4.26, 16.88, 17.42, 17.57, 0.5, 3.23, 5.67, 15.48),
    3: (148.25, 5.03, 1.5, 62.79, 1.27, 3.21, 2.48, 24.2, 9.83),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (-0.529634, -2.2601e-05, 1.07748e-07, -2.96223e-08, 7.23156e-10),
    14: (-241.36, -2.87477e-05, 3.05881e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d11, d12, d19, d21, d24):
    """Surfaces 1 to 28: radius, thickness, (index, Abbe number)."""
    return [
        (112.067, 1.8, (1.8061, 33.3)),  # 1
        (52.885, 5.03, (1.497, 81.5)),
        (-218.6, 0.18, None),
        (45.553, 3.22, (1.59282, 68.6)),
        (131.49, d5, None),  # 5
        (120.679, 0.95, (1.883, 40.8)),
        (8.615, 4.92, None),
        (-34.305, 0.7, (1.7725, 49.6)),
        (28.642, 0.2, None),
        (16.947, 2.3, (1.92286, 18.9)),  # 10
        (89.165, d11, None),
        (INF, d12, None),  # 12: stop
        (9.778, 4.3, (1.55332, 71.7)),
        (-74.715, 1.67, None),
        (38.527, 0.5, (1.64769, 33.8)),  # 15
        (10.092, 0.37, None),
        (13.822, 0.5, (1.804, 46.6)),
        (8.013, 2.11, (1.48749, 70.2)),
        (-31.006, d19, None),
        (-564.447, 0.7, (1.48749, 70.2)),  # 20
        (26.449, d21, None),
        (20.74, 2.25, (1.7859, 44.2)),
        (-55.591, 1.26, (1.94595, 18)),
        (-1698.441, d24, None),
        (INF, 0.3, (1.51633, 64.1)),  # 25
        (INF, 0.47, None),
        (INF, 0.5, (1.51633, 64.1)),
        (INF, 0.53, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8976271B2/example-8")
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
