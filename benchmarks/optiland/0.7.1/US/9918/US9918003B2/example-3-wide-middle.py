"""Miniature camera lens, 6 elements, 7.5 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 2.60417

ASPHERES = {  # surface: K, A4, A6
    1: (90.0, -0.000839451, 2.35285e-05),
    2: (-5.34082, 0.00403329, -1.66191e-05),
    3: (63.3715, 0.00267153, -0.000161664),
    4: (-5.22262, -0.00137728, 2.77794e-05),
    5: (-2.62749, -0.00955365, 0.000240785),
    6: (-5.84224, -0.006942, 0.000186444),
    8: (90.0, 0.00835122, 0.000158826),
    9: (-10.3311, 0.00342515, 0.000646597),
    10: (-3.10477, 0.00357728, 0.000157487),
    11: (-3.74031, -0.00081847, 0.000437137),
    12: (-90.0, -0.00797372, 0.000360044),
    13: (-11.9739, -0.00383591, 0.00041278),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (246.153, 1.15, 1.6968),  # 1
    (6.0, 2.75, None),
    (27.183, 1.55, 1.5924),
    (-4.038, 0.5, None),
    (5.849, 0.8, 1.80518),  # 5
    (3.626, 0.43, None),
    (INF, 1.56, None),
    (-30.741, 1.2, 1.64),
    (-6.722, 0.59, None),
    (5.066, 1.65, 1.5924),  # 10
    (6.28, 1.37, None),
    (18.583, 1.0, 1.84666),
    (6.571, 3.451168, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US9918003B2/example-3-wide-middle")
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
lens = build(ROWS, angle=27.32)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
