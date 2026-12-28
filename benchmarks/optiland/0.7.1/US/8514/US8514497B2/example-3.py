"""US8514497B2/example-3: zoom lens, 7 elements, 4.43 to 21.4 mm, f/2.88 to 6.18. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d4, d12, d14, d16
    1: (4.43, 2.88, 41.18, 12.89, 2.75, 3.05, 1.009085),
    2: (12.99, 4.33, 16.61, 2.33, 11.89, 3.26, 1.036211),
    3: (21.4, 6.18, 10.26, 0.18, 21.03, 3.47, 1.089987),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 5.65184e-05, -1.21487e-06, -3.18748e-09, 0.0),
    2: (-0.700756, 2.62039e-05, 3.49027e-06, -2.61856e-07, 1.51007e-09),
    5: (-0.284282, -2.69892e-04, 1.85259e-06, -8.89015e-07, 6.29859e-08),
    13: (-15878.1, -1.79084e-04, 1.75362e-05, -1.11533e-06, 2.74547e-08),
}  # fmt: skip


def rows(d4, d12, d14, d16):
    """Surfaces 1 to 16: radius, thickness, (index, Abbe number)."""
    return [
        (-178.613, 1.05, (1.985, 29.1)),  # 1
        (5.772, 1.65, None),
        (10.309, 1.52, (2.194, 14.6)),
        (20.335, d4, None),
        (5.42, 1.47, (1.85135, 40.1)),  # 5
        (36.506, 0.2, None),
        (5.766, 1.05, (1.59201, 67)),
        (-116.735, 0.4, (1.80518, 25.4)),
        (3.635, 0.82, None),
        (54.983, 0.97, (1.72916, 54.7)),  # 10
        (-14.049, 0.5, None),
        (INF, d12, None),  # 12: stop
        (-400.624, 1.41, (1.6968, 55.5)),
        (-18.47, d14, None),
        (INF, 0.8, (1.51633, 64.1)),  # 15
        (INF, d16, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8514497B2/example-3")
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
