"""Camera lens, 13 elements, 14.42 mm, f/3.61. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 3.99446

ASPHERES = {  # surface: K, A4, A6
    3: (0.0, 1.44108e-06, 0.0),
    6: (0.0, 1.44389e-05, 1.22266e-07),
    14: (0.0, 0.000170402, 1.61644e-06),
    16: (0.0, -8.3786e-05, 3.14354e-07),
    24: (0.0, 3.17288e-06, -1.72491e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (31.9608, 1.0, 1.84666),  # 1
    (20.4321, 5.6882, 1.772),
    (409.9525, 1.0644, None),
    (401.629, 0.85, 1.91082),
    (9.7821, 3.9654, None),  # 5
    (-24.9005, 1.0, 1.694),
    (31.5645, 0.15, None),
    (20.338, 1.9991, 1.94595),
    (130.772, 14.9577, None),
    (10.4356, 2.1189, 1.70154),  # 10
    (19.5283, 0.15, None),
    (9.9763, 0.5, 1.90366),
    (6.4991, 2.3793, 1.512),
    (12.9735, 2.2636, None),
    (INF, 3.5, None),  # 15
    (17.0523, 3.1893, 1.5425),
    (-10.1879, 0.5, 1.78472),
    (-16.0374, 3.1, None),
    (18.5254, 0.6, 1.8061),
    (10.9853, 4.3231, None),  # 20
    (-17.0297, 0.6, 1.8061),
    (-32.9561, 2.2873, None),
    (131.4028, 3.8636, 1.81),
    (-34.0204, 14.949, None),  # 24
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US8537249B2/embodiment-7")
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
lens = build(ROWS, angle=39.9647)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
