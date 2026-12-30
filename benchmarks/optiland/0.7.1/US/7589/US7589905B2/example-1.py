"""Wide-angle lens, 15 elements, 14.2 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16
EPD = 4.89655

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-0.831168, -5.8768e-06, -2.09911e-09, -2.83619e-11, 1.58639e-14),
    29: (0.0, 2.12768e-05, -1.43503e-08, 4.82905e-10, -5.43468e-13),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (50.3471, 3.5, 1.80518),  # 1
    (29.3671, 8.54, None),
    (51.3387, 3.5, 1.58312),
    (16.0862, 9.14, None),
    (60.7996, 6.27, 1.65411),  # 5
    (-157.9678, 1.24, None),
    (-111.3574, 2.0, 1.60311),
    (17.1852, 6.91, None),
    (-80.2956, 2.0, 1.60311),
    (17.4553, 7.2, 1.65411),  # 10
    (-130.8727, 0.15, None),
    (41.4919, 3.51, 1.69894),
    (-427.9398, 6.44, None),
    (26.4145, 2.46, 1.58267),
    (9153.9089, 3.18, None),  # 15
    (INF, 1.34, None),
    (-72.7688, 1.0, 1.8348),
    (32.6144, 0.15, None),
    (16.2812, 3.39, 1.5927),
    (-47.1917, 0.15, None),  # 20
    (338.4792, 1.0, 1.834),
    (10.4916, 5.16, 1.497),
    (-15.6629, 1.61, None),
    (-10.489, 1.2, 1.834),
    (-88.1324, 0.15, None),  # 25
    (78.3131, 7.18, 1.497),
    (-13.9705, 0.15, None),
    (-69.8214, 4.5, 1.58312),
    (-23.1579, 40.387038, None),  # 29
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US7589905B2/example-1")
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
lens = build(ROWS, angle=57.2)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
