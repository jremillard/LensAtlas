"""US12809138B2/example-13: zoom lens, 10 elements, 14.42 to 29.1 mm, f/4.1 to 6.28. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d8, d17, d19
    1: (14.42, 4.1, 43.44, 16.17, 2.79, 3.84),
    2: (20.24, 5.06, None, 8.48, 0.79, 13.52),
    3: (29.1, 6.28, None, 0.8, 2.42, 19.58),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -1.14002e-04, 1.79201e-06, -9.57523e-09),
    4: (0.0, -1.76654e-04, 1.8962e-06, -1.42839e-08),
    18: (0.0, 9.49757e-04, 5.59399e-06, -2.76077e-07),
    19: (0.0, 8.99649e-04, 3.06165e-06, -1.04329e-07),
}  # fmt: skip


def rows(d8, d17, d19):
    """Surfaces 1 to 21: radius, thickness, (index, Abbe number)."""
    return [
        (206.545, 1.3, (1.72916, 54.7)),  # 1
        (11.33, 4.19, None),
        (62.888, 1.81, (1.5311, 55.9)),
        (20.219, 0.8, None),
        (24.916, 2.72, (1.90043, 37.4)),  # 5
        (-390.408, 2.23, None),
        (-25.898, 1.02, (1.43875, 94.7)),
        (-47.695, d8, None),
        (18.212, 1.4, (1.6968, 55.5)),
        (63.288, 2.25, None),  # 10
        (INF, 0.8, None),  # 11: stop
        (11.731, 2.68, (1.53775, 74.7)),
        (-13.536, 0.17, None),
        (-12.668, 1.5, (1.57099, 50.8)),
        (6.966, 0.63, None),  # 15
        (8.05, 3.16, (1.43875, 94.7)),
        (-26.152, d17, None),
        (-12.552, 1.5, (1.5311, 55.9)),
        (-21.575, d19, None),
        (-28.27, 2.55, (1.497, 81.5)),  # 20
        (-19.416, 16.1, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12809138B2/example-13")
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
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
