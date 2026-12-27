"""US11221463B2/example-5: zoom lens, 14 elements, 8.15 to 24.51 mm, f/4.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d9, d11, d21
    1: (8.15, 4.08, 57.07, 25.83, 23.3, 1.0),
    2: (14.14, 4.08, None, 8.69, 14.36, 15.95),
    3: (24.51, 4.08, None, 2.0, 4.72, 37.65),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.15752e-05, -5.74948e-08, 6.26669e-11, -3.53264e-13),
    4: (-0.763, -9.34634e-06, 3.69675e-08, -7.49656e-10, 1.01367e-12),
    10: (0.0, -7.98686e-06, 9.90871e-08, 0.0, 0.0),
    11: (0.0, -1.4548e-07, 9.2358e-08, 0.0, 0.0),
    13: (0.0, -1.69409e-05, -1.73022e-08, -2.80686e-10, 0.0),
    14: (0.0, 2.09498e-05, -5.10466e-08, 6.19485e-12, 0.0),
    22: (0.0, 3.73317e-05, -8.88133e-08, 0.0, 0.0),
    23: (0.0, 6.43976e-05, -1.82148e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d9, d11, d21):
    """Surfaces 1 to 25: radius, thickness, (index, Abbe number)."""
    return [
        (98.251, 2.4, (1.7725, 49.6)),  # 1
        (19.683, 1.82, None),
        (19.397, 2.03, (1.7432, 49.34)),
        (11.656, 12.98, None),
        (-50.99, 1.8, (1.437, 95.1)),  # 5
        (44.992, 4.8, (1.90043, 37.37)),
        (-66.245, 1.5, None),
        (-33.708, 1.0, (1.59522, 67.74)),
        (155.837, d9, None),
        (34.594, 2.5, (1.55332, 71.68)),  # 10
        (-2616.25, d11, None),
        (INF, 1.3, None),  # 12: stop
        (16.181, 5.73, (1.497, 81.54)),
        (-54.737, 2.07, None),
        (26.845, 1.45, (1.437, 95.1)),  # 15
        (122.794, 1.0, (1.816, 46.62)),
        (15.549, 0.79, None),
        (37.655, 3.94, (1.497, 81.61)),
        (-11.558, 0.9, (1.816, 46.62)),
        (40.5, 4.41, (1.54072, 47.23)),  # 20
        (-15.125, d21, None),
        (63.681, 4.8, (1.4971, 81.56)),
        (-32.121, 1.0, None),
        (-26.3, 1.5, (2.001, 29.13)),
        (-41.916, 15.95, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11221463B2/example-5")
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
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
