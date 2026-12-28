"""US9291800B2/example-5: wide-angle lens, 6 elements, 2 mm, f/1.44. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 2 / 1.44
HALF_FIELD = 59.91

ROWS = [  # radius, thickness, (index, Abbe number)
    (12.783, 0.8, (1.7725, 49.6)),  # 1
    (5.451, 2.19, None),
    (6.519, 0.8, (1.55332, 71.7)),
    (2.139, 4.69, None),
    (18.835, 3.22, (1.95906, 17.5)),  # 5
    (-44.018, 1.89, None),
    (INF, 0.71, None),  # 7: stop
    (8.237, 3.4, (1.43875, 94.9)),
    (-4.044, 0.8, (1.95906, 17.5)),
    (-7.68, 0.53, None),  # 10
    (9.309, 3.13, (1.55332, 71.7)),
    (-4.944, 3.9, None),
    (INF, 0.5, (1.51633, 64.1)),
    (INF, 0.5, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-2.13664, -1.03063e-04, -1.07352e-04, 7.73577e-06, -2.2929e-07, 2.97657e-09),
    4: (-0.960291, 2.24345e-04, -3.85137e-04, 2.07413e-05, -4.35811e-07, 2.73398e-08),
    11: (-2.31297, -3.55059e-04, 2.80314e-05, 6.45316e-06, -1.0493e-07, 1.40978e-09),
    12: (-4.62509, -1.10781e-03, 1.05266e-04, 4.66334e-06, -4.58068e-07, 4.11357e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9291800B2/example-5")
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
# From surface 12, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[11:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
