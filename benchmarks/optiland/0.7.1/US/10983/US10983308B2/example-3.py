"""US10983308B2/example-3: camera lens, 4 elements, 3.38 mm, f/1.98. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.38 / 1.98
HALF_FIELD = 36.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (17.7532, 1.0, (1.72916, 54.7)),  # 1
    (2.8259, 5.19, None),
    (INF, 0.0, None),  # 3: stop
    (4.1573, 3.4, (1.55332, 71.7)),
    (-8.8716, 0.1, None),  # 5
    (4.7063, 2.8, (1.59282, 68.7)),
    (-4.7063, 0.84, (1.82115, 24.1)),
    (11.142, 2.8139, None),
    (INF, 0.7, (1.5168, 64.1)),
    (INF, 0.1, None),  # 10
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    4: (-0.0210398, -2.06343e-04, 5.80482e-05, 2.39433e-05, -2.20384e-06, -6.299e-08, -6.74156e-09),
    5: (-9.37857, 7.31715e-04, 3.84169e-04, -7.88239e-05, 2.24097e-05, 7.31955e-07, -3.22748e-07),
    8: (-123.853, 1.93153e-02, -5.37485e-03, 1.77277e-03, -3.09542e-04, 2.22329e-05, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10983308B2/example-3")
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
