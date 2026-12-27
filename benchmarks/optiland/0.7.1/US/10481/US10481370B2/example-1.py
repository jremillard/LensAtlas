"""US10481370B2/example-1: camera lens, 7 elements, 1 mm, f/2.87. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 1 / 2.87
HALF_FIELD = 38.66

ROWS = [  # radius, thickness, (index, Abbe number)
    (8.9738, 0.0649, (1.51823, 58.82)),  # 1
    (0.4819, 0.2865, None),
    (0.7445, 0.1189, (1.72916, 54.61)),
    (1.6219, 0.0676, None),
    (1.0084, 0.1568, (1.816, 46.59)),  # 5
    (-0.7623, 0.0757, (1.60342, 38.03)),
    (8.5872, 0.0703, None),
    (INF, 0.127, None),  # 8: stop
    (-0.6482, 0.0432, (1.80809, 22.74)),
    (-11.281, 0.0108, None),  # 10
    (-3.7444, 0.1135, (1.816, 46.59)),
    (-0.7338, 0.0054, None),
    (-1.6423, 0.0757, (1.80139, 45.46)),
    (-1.0658, 0.8, None),
    (INF, 0.0508, (1.5168, 64.2)),  # 15
    (INF, 0.0703, None),
    (INF, 0.0378, (1.5168, 64.2)),
    (INF, 0.0763, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (0.0, 7.29513e-01, 3.24822e+00, 0.0, 3.1024e+01),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10481370B2/example-1")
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
# From surface 14, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[13:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
