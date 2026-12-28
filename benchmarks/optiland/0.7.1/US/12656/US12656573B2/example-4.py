"""US12656573B2/example-4: camera lens, 7 elements, 12.4 mm, f/1.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5  # not given in the patent
EPD = 12.4 / 1.2
HALF_FIELD = 32.83

ROWS = [  # radius, thickness, (index, Abbe number)
    (-13.868, 1.0, (1.56732, 42.8)),  # 1
    (50.002, 0.36, None),
    (12.482, 1.5, (2.001, 29.1)),
    (22.261, 1.76, None),
    (INF, -0.81, None),  # 5: stop
    (13.699, 2.63, (1.76802, 49.2)),
    (-38.118, 0.1, None),
    (17.204, 3.11, (1.497, 81.5)),
    (-16.333, 0.46, (1.89286, 20.4)),
    (14.0, 0.49, None),  # 10
    (18.318, 3.8, (2.001, 29.1)),
    (-22.325, 4.22, None),
    (-19.695, 1.2, (1.5311, 55.9)),
    (16.255, 0.97, None),
    (INF, 1.0, (1.51633, 64.1)),  # 15
    (INF, 0.45, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, -1.54601e-04, 7.86515e-07, -4.25057e-08, 0.0, 0.0),
    7: (0.0, 9.17321e-05, 4.92069e-08, -2.57543e-08, 0.0, 0.0),
    13: (0.0, -3.60228e-03, 1.48933e-04, -5.68173e-06, 1.33854e-07, -1.40815e-09),
    14: (0.0, -2.44186e-03, 9.07676e-05, -2.27946e-06, 3.20157e-08, -1.96449e-10),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12656573B2/example-4")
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
