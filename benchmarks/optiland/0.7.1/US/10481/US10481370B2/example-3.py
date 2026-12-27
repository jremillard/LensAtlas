"""US10481370B2/example-3: camera lens, 6 elements, 1 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 1 / 2.88
HALF_FIELD = 38.66

ROWS = [  # radius, thickness, (index, Abbe number)
    (9.7931, 0.0541, (1.58913, 61.22)),  # 1
    (0.5154, 0.2811, None),
    (0.5453, 0.1514, (1.72916, 54.61)),
    (1.7533, 0.0432, None),
    (1.0662, 0.1703, (1.816, 46.59)),  # 5
    (-1.1441, 0.0432, (1.69895, 30.13)),
    (5.1348, 0.073, None),
    (INF, 0.0757, None),  # 8: stop
    (-0.5394, 0.0432, (1.72825, 28.38)),
    (1.1332, 0.1622, (1.85135, 40.1)),  # 10
    (-0.7326, 0.8, None),
    (INF, 0.0508, (1.5168, 64.2)),
    (INF, 0.0703, None),
    (INF, 0.0378, (1.5168, 64.2)),
    (INF, 0.0352, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, 1.50488e+00, 6.65086e-01, 0.0, -5.28484e+02),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10481370B2/example-3")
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
# From surface 11, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[10:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
