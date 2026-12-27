"""US10983308B2/example-4: camera lens, 4 elements, 3.39 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.39 / 2
HALF_FIELD = 36.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (13.6018, 1.25, (1.8042, 46.5)),  # 1
    (2.6958, 4.8, None),
    (INF, 0.0, None),  # 3: stop
    (4.2694, 3.25, (1.55332, 71.7)),
    (-8.2461, 0.8, None),  # 5
    (4.3326, 2.65, (1.618, 63.3)),
    (-4.3326, 0.6, (1.82115, 24.1)),
    (9.7222, 2.8354, None),
    (INF, 0.7, (1.5168, 64.1)),
    (INF, 0.1, None),  # 10
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    4: (0.0327224, -6.02144e-05, 7.15236e-05, 2.4153e-05, -1.96383e-06, -4.2642e-08, -5.31044e-09),
    5: (-7.07866, 5.97417e-04, 4.65027e-04, -7.44752e-05, 1.92058e-05, 2.55924e-07, -1.77707e-07),
    8: (-105.829, 2.06596e-02, -5.60563e-03, 1.70685e-03, -2.84345e-04, 1.88378e-05, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10983308B2/example-4")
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
