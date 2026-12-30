"""Telephoto lens, 6 elements, 70 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 37.8378

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    9: (0.0, -2.44755e-05, -1.15532e-07, 4.82289e-11, 3.50956e-12, -3.6645e-14),
    10: (0.0, -1.53594e-05, -6.43135e-08, -4.65667e-11, 7.05869e-13, -8.22743e-15),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (41.334, 5.8, 1.8061),  # 1
    (185.916, 0.2, None),
    (22.947, 9.0, 1.6968),
    (135.554, 1.5, 1.8),
    (15.457, 6.7, None),  # 5
    (INF, 7.0, None),
    (-34.225, 1.5, 1.6727),
    (-500.0, 2.75, None),
    (-39.888, 5.0, 1.5311),
    (-27.362, 2.45, None),  # 10
    (161.836, 5.0, 1.76385),
    (-50.994, 36.618081, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US11835692B2/example-3")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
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
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
lens = build(ROWS, angle=6.0)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
