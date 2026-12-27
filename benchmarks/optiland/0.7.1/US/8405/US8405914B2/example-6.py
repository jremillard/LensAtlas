"""US8405914B2/example-6: zoom lens, 11 elements, 6.87 to 19.57 mm, f/4.04 to 5.63. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d6, d11, d14, d19, d21, d25
    1: (6.87, 4.04, 30.6, 0.45, 5.913, 5.232, 3.01, 3.314, 0.580131),
    2: (11.5, 4.77, None, 2.962, 3.401, 2.918, 3.051, 5.587, 0.562112),
    3: (19.57, 5.63, None, 5.17, 1.193, 0.5, 3.0, 8.056, 0.574707),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    5: (0.0, -1.06012e-04, -5.40796e-06, 7.12809e-07, -3.23538e-08, 5.97394e-10),
    6: (0.0, 2.74851e-05, -5.8821e-06, 9.66924e-07, -4.98151e-08, 9.83116e-10),
    13: (0.0, -1.28727e-04, -5.95887e-06, 1.12441e-06, -1.28753e-07, 0.0),
    15: (0.0, -3.18593e-04, 9.83999e-06, -1.438e-06, 1.37381e-07, 0.0),
    20: (0.0, 3.2651e-04, 6.85861e-06, -1.64181e-05, 1.89533e-06, 0.0),
    21: (0.0, -2.4699e-04, 1.19056e-06, -4.31224e-05, 3.70871e-06, 0.0),
    22: (0.0, -3.52353e-03, 3.39536e-04, -3.09308e-05, 1.6631e-06, -3.65145e-08),
    23: (0.0, -6.55134e-03, 5.13038e-04, -3.99815e-05, 1.91978e-06, -3.80232e-08),
}  # fmt: skip


def rows(d6, d11, d14, d19, d21, d25):
    """Surfaces 1 to 25: radius, thickness, (index, Abbe number)."""
    return [
        (-40.544, 0.6, (1.9211, 22.4)),  # 1
        (29.995, 0.69, None),
        (INF, 7.24, (1.84666, 23.8)),
        (INF, 0.2, None),
        (13.82, 2.32, (1.80139, 45.4)),  # 5
        (-19.944, d6, None),
        (-41.166, 0.5, (1.90366, 31.3)),
        (7.616, 1.3, None),
        (-12.754, 0.5, (1.72916, 54.7)),
        (8.089, 1.27, (1.9211, 22.4)),  # 10
        (-180.221, d11, None),
        (INF, 0.2, None),  # 12: stop
        (10.571, 0.93, (1.80892, 40.5)),
        (28.627, d14, None),
        (7.369, 1.24, (1.58313, 59.4)),  # 15
        (-244.489, 0.87, None),
        (12.582, 0.5, (1.90366, 31.3)),
        (4.284, 1.85, (1.497, 81.6)),
        (-21.061, d19, None),
        (5.218, 0.89, (1.607, 27)),  # 20
        (3.556, d21, None),
        (11.492, 1.83, (1.53048, 55.7)),
        (13.377, 2.47, None),
        (INF, 0.78, (1.51633, 64.2)),
        (INF, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8405914B2/example-6")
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
    # From surface 23, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[22:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
