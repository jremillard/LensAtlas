"""US8675278B2/embodiment-1: zoom lens, 12 elements, 4.5 to 81 mm, f/3.6 to 6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d6, d12, d20, d24, d28
    1: (4.5, 3.6, 44.2, 0.4, 15.965, 5.652, 3.827, 0.591674),
    2: (19.0, 5.0, 11.5, 15.22, 5.066, 8.434, 10.2, 0.594229),
    3: (81.0, 6.0, 2.9, 27.605, 1.051, 18.949, 2.001, 0.601552),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, -1.256e-04, -1.086e-05, 6.229e-07, -1.204e-08),
    12: (0.0, -2.53e-05, -1.826e-06, 3.07e-07, 0.0),
    14: (-1.0, -9.41e-05, 1.106e-05, -1.277e-06, -1.31e-07),
    15: (0.0, 1.956e-05, 1.987e-05, -3.049e-06, 0.0),
    21: (0.0, -1.644e-04, 2.742e-05, -2.153e-06, 5.474e-08),
    22: (0.0, 1.804e-03, -1.278e-04, 8.715e-07, 5.781e-08),
    23: (0.0, 1.804e-03, -1.386e-04, 2.779e-06, 0.0),
}  # fmt: skip


def rows(d6, d12, d20, d24, d28):
    """Surfaces 1 to 28: radius, thickness, (index, Abbe number)."""
    return [
        (36.718, 0.85, (2.001, 29.1)),  # 1
        (25.114, 0.229, None),
        (25.925, 3.3, (1.435, 95)),
        (-6882.285, 0.1, None),
        (25.493, 2.65, (1.59282, 68.6)),  # 5
        (199.262, d6, None),
        (97.32, 0.7, (1.83481, 42.7)),
        (5.594, 2.6, None),
        (-17.397, 0.7, (1.755, 52.3)),
        (8.036, 0.1, None),  # 10
        (7.275, 1.92, (1.82115, 24.1)),
        (-1000.0, d12, None),
        (INF, 0.6, None),  # 13: stop
        (7.742, 1.28, (1.59201, 67)),
        (-49.584, 0.1, None),  # 15
        (6.842, 1.6, (1.497, 81.6)),
        (-16.81, 0.65, (1.90366, 31.3)),
        (-40.539, 0.1, None),
        (8.943, 0.6, (1.91082, 35.2)),
        (4.195, d20, None),  # 20
        (12.526, 2.46, (1.54358, 55.7)),
        (-13.493, 0.1, None),
        (-12.518, 0.7, (1.60641, 27.2)),
        (-81.176, d24, None),
        (INF, 0.3, (1.5168, 64.2)),  # 25
        (INF, 0.56, None),
        (INF, 0.5, (1.5168, 64.2)),
        (INF, d28, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8675278B2/embodiment-1")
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
