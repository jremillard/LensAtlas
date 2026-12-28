"""US9671587B2/example-1: miniature camera lens, 4 elements, 4.12 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.12 / 1.9
HALF_FIELD = 35.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.402, None),  # 1: stop
    (1.644, 0.748, (1.544, 55.57)),
    (90.0, 0.052, None),
    (11.613, 0.215, (1.635, 23.91)),
    (2.517, 0.466, None),  # 5
    (INF, 0.633, (1.535, 56.16)),
    (INF, 0.323, None),
    (-8.155, 0.503, (1.544, 55.57)),
    (-1.308, 0.476, None),
    (-6.842, 0.397, (1.535, 56.16)),  # 10
    (1.697, 0.23, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.727, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.4117, -3.212e-03, -6.023e-03, -1.309e-02, 2.252e-03, 1.951e-02, -1.568e-02),
    3: (0.0, -1.135e-01, 3.552e-01, -6.586e-01, 8.274e-01, -6.098e-01, 1.774e-01),
    4: (0.0, -2.139e-01, 6.165e-01, -9.869e-01, 1.112e+00, -7.857e-01, 2.355e-01),
    5: (-2.373, -9.186e-02, 3.325e-01, -3.704e-01, 3.025e-01, -1.589e-01, 5.025e-02),
    6: (0.0, -1.293e-01, 2.269e-02, -6.079e-02, 5.781e-02, -2.733e-02, 0.0),
    7: (0.0, -9.599e-02, -2.196e-02, -1.083e-02, 5.841e-03, 0.0, 0.0),
    8: (0.0, 9.295e-03, -1.398e-02, -2.102e-02, 8.422e-03, -6.68e-05, 0.0),
    9: (-4.298, -5.197e-02, 5.262e-02, -2.682e-02, 6.45e-03, -3.728e-04, 0.0),
    10: (0.0, -8.398e-02, 1.24e-02, 3.929e-03, -9.315e-04, 4.98e-05, 0.0),
    11: (-8.721, -7.147e-02, 2.276e-02, -6.033e-03, 9.777e-04, -8.205e-05, 2.803e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9671587B2/example-1")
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
