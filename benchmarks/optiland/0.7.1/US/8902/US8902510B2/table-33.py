"""US8902510B2/table-33: zoom lens, 10 elements, 5.14 to 14.81 mm, f/2.8 to 4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d9, d19, d23
    1: (5.14, 2.8, 45.7, 22.329, 9.127, 0.528796),
    2: (10.0, 3.6, 25.3, 7.129, 14.721, 0.528906),
    3: (14.81, 4.5, 17.5, 1.913, 20.252, 0.528518),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -7.476e-05, -1.42e-07, -5.522e-09),
    13: (0.0, -2.224e-04, -8.78e-06, 0.0),
    14: (0.0, -1.259e-04, -1.301e-05, 1.531e-07),
    18: (0.0, 3.293e-04, -1.557e-06, 0.0),
    19: (0.0, 5.54e-04, 1.037e-05, 0.0),
}  # fmt: skip


def rows(d9, d19, d23):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (24.013, 1.637, (1.7725, 49.6)),  # 1
        (14.571, 0.2, (1.52972, 42.7)),
        (11.842, 1.683, None),
        (19.641, 1.2, (1.8042, 46.5)),
        (9.766, 2.985, None),  # 5
        (118.199, 1.2, (1.7725, 49.6)),
        (11.391, 3.494, None),
        (17.332, 2.489, (1.84666, 23.8)),
        (62.012, d9, None),
        (INF, 1.0, None),  # 10: stop
        (8.814, 1.943, (1.48749, 70.4)),
        (110.518, 0.5, None),
        (19.869, 1.6, (1.497, 81.6)),
        (-135.131, 0.292, None),
        (14.345, 2.602, (1.497, 81.6)),  # 15
        (-11.35, 3.048, (1.8061, 40.7)),
        (7.191, 0.312, None),
        (8.878, 2.224, (1.55332, 71.7)),
        (-20.499, d19, None),
        (INF, 0.5, (1.51633, 64.1)),  # 20
        (INF, 0.62, None),
        (INF, 0.5, (1.51633, 64.1)),
        (INF, d23, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8902510B2/table-33")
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
