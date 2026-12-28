"""US7982967B2/example-5: zoom lens, 11 elements, 5.12 to 26.13 mm, f/2.87 to 3.95. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d5, d11, d12, d19, d21, d23, d25
    1: (5.12, 2.87, 34.24, 0.7, 33.16, 8.25, 2.84, 5.87, 7.11, 0.988807),
    2: (12.25, 3.81, 17.56, 14.03, 17.52, 1.98, 3.26, 5.81, 14.39, 0.99641),
    3: (146.99, 5.27, 1.51, 59.02, 1.48, 1.48, 8.38, 16.97, 9.58, 0.991429),
    4: (6.46, 3.2, 30.94, 2.59, 28.54, 4.96, 3.52, 6.13, 8.08, 0.992921),
    5: (26.13, 3.95, 8.43, 33.79, 7.22, 5.22, 1.9, 6.7, 20.59, 1.001932),
}

ASPHERES = {  # surface: K, A4, A6, A8
    13: (-1.47174, 7.5383e-05, 3.99057e-08, -1.91817e-09),
    14: (5.37662, 2.13359e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d11, d12, d19, d21, d23, d25):
    """Surfaces 1 to 25: radius, thickness, (index, Abbe number)."""
    return [
        (124.971, 1.6, (1.8061, 33.3)),  # 1
        (46.299, 4.8, (1.497, 81.5)),
        (-362.872, 0.2, None),
        (47.297, 3.7, (1.63854, 55.4)),
        (315.816, d5, None),  # 5
        (82.996, 1.0, (1.883, 40.8)),
        (8.082, 4.2, None),
        (-22.909, 0.7, (1.83481, 42.7)),
        (52.841, 0.2, None),
        (19.73, 2.0, (1.94595, 18)),  # 10
        (689.144, d11, None),
        (INF, d12, None),  # 12: stop
        (9.995, 3.0, (1.58313, 59.4)),
        (-65.864, 2.96, None),
        (23.488, 0.7, (1.84666, 23.9)),  # 15
        (9.058, 0.8, None),
        (20.907, 2.0, (1.48749, 70.2)),
        (-22.252, 0.3, None),
        (INF, d19, None),
        (-20.003, 1.0, (1.48749, 70.2)),  # 20
        (-126.687, d21, None),
        (22.124, 2.0, (1.48749, 70.2)),
        (-69.297, d23, None),
        (INF, 1.0, (1.51633, 64.1)),
        (INF, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7982967B2/example-5")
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
    # From surface 23, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[22:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
