"""US10983308B2/example-7: camera lens, 4 elements, 3.38 mm, f/2.01. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.38 / 2.01
HALF_FIELD = 36.65

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.9999, 1.95, (1.7725, 49.5)),  # 1
    (1.5584, 1.45, None),
    (INF, 0.2, None),  # 3: stop
    (-4.5501, 2.0, (1.59282, 68.7)),
    (-2.9057, 0.1, None),  # 5
    (4.8916, 1.6, (1.94595, 18)),
    (3.0, 2.9, (1.55332, 71.7)),
    (-3.1877, 3.2484, None),
    (INF, 0.7, (1.5168, 64.1)),
    (INF, 0.1, None),  # 10
]

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-0.134662, 7.86035e-03, -9.30686e-03, 6.81086e-03),
    8: (-0.69191, 3.98207e-03, -4.17633e-05, -5.17118e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10983308B2/example-7")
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
# From surface 8, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[7:-1])
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
