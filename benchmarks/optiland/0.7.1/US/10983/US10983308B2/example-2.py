"""US10983308B2/example-2: camera lens, 4 elements, 3.39 mm, f/2. Optiland 0.7.1.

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
    (20.3979, 1.0, (1.72916, 54.7)),  # 1
    (3.0467, 6.05, None),
    (INF, 0.21, None),  # 3: stop
    (3.795, 2.35, (1.618, 63.3)),
    (-17.6652, 0.1, None),  # 5
    (5.1261, 2.4, (1.56907, 71.3)),
    (-3.4017, 0.6, (1.82115, 24.1)),
    (15.5102, 3.3593, None),
    (INF, 0.7, (1.5168, 64.1)),
    (INF, 0.1, None),  # 10
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (-1.96859, -1.6846e-03, 1.62125e-04, -2.73929e-04, 4.44138e-05, -4.2136e-06),
    7: (-0.295565, 3.28313e-02, -1.6372e-02, 5.35653e-03, -1.02426e-03, 6.30901e-05),
    8: (-1.94395, 1.94614e-02, -5.10962e-03, 1.7653e-03, -3.43493e-04, 2.24435e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10983308B2/example-2")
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
