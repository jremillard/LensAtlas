"""US8363333B2/table-9: camera lens, 12 elements, 89.52 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 89.52 / 2.9
HALF_FIELD = 21.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (62.821, 3.3, (1.80139, 45.5)),  # 1
    (36.034, 11.412, None),
    (339.159, 5.307, (1.72916, 54.7)),
    (-125.685, 3.212, None),
    (78.475, 5.315, (1.60311, 60.7)),  # 5
    (-6700.464, 4.0, None),
    (3268.564, 1.9, (1.56883, 56)),
    (41.96, 8.059, None),
    (-49.199, 4.99, (1.70154, 41.2)),
    (45.823, 13.058, (1.83481, 42.7)),  # 10
    (-50.103, 18.019, None),
    (INF, 31.162, None),  # 12: stop
    (216.108, 5.019, (1.497, 81.6)),
    (-71.779, 0.1, None),
    (74.031, 6.864, (1.60311, 60.7)),  # 15
    (-69.998, 3.256, (1.84666, 23.8)),
    (-837.79, 2.5, None),
    (172.777, 1.9, (1.72342, 38)),
    (41.56, 2.779, None),
    (117.629, 1.9, (1.60311, 60.7)),  # 20
    (50.196, 1.85, None),
    (47.851, 4.587, (1.80518, 25.5)),
    (117.265, 69.773009, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, 4.551e-07, -5.499e-11, 1.475e-13),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8363333B2/table-9")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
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
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("EPD", EPD)
lens.fields.set_type("angle")
lens.fields.add(y=0)
lens.fields.add(y=HALF_FIELD)
lens.wavelengths.add(WAVELENGTH, is_primary=True)
lens.ray_tracer.set_aiming("robust")


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def chief_ray_height(lens):
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {"f": value(lens.paraxial.f2())}
out["bf"] = paraxial_focus(lens)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
